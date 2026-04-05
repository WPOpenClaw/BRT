#!/usr/bin/env python3
"""
Drift Database — SQLite persistence layer
===========================================

Stores citizens, posts, shares, and feed items.
All data Merkle-anchored. All queries bounded.
"""

import sqlite3
from pathlib import Path

from drift.engine import (
    CitizenAnchor, DriftPost, DriftShare, UserMetrics,
)

DB_PATH = Path(__file__).parent / "data" / "drift.db"


def get_db(db_path: Path = DB_PATH) -> sqlite3.Connection:
    """Get a database connection with WAL mode for concurrency."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def init_db(conn: sqlite3.Connection):
    """Create tables if they don't exist."""
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS citizens (
            anchor_hash   TEXT PRIMARY KEY,
            display_name  TEXT NOT NULL,
            identity_hash TEXT NOT NULL,
            created_at    INTEGER NOT NULL,
            chain_length  INTEGER DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS posts (
            post_hash      TEXT PRIMARY KEY,
            author_anchor  TEXT NOT NULL,
            content        TEXT NOT NULL,
            confidence     REAL NOT NULL CHECK (confidence >= 0 AND confidence <= 0.9375),
            tag            TEXT NOT NULL CHECK (tag IN ('FACT','OPINION','ALTERED','FABRICATION')),
            timestamp      INTEGER NOT NULL,
            prev_hash      TEXT DEFAULT '',
            FOREIGN KEY (author_anchor) REFERENCES citizens(anchor_hash)
        );

        CREATE TABLE IF NOT EXISTS shares (
            share_hash     TEXT PRIMARY KEY,
            original_hash  TEXT NOT NULL,
            sharer_anchor  TEXT NOT NULL,
            comment        TEXT DEFAULT '',
            drift_score    REAL NOT NULL,
            tag            TEXT NOT NULL CHECK (tag IN ('FACT','OPINION','ALTERED','FABRICATION')),
            timestamp      INTEGER NOT NULL,
            FOREIGN KEY (original_hash) REFERENCES posts(post_hash),
            FOREIGN KEY (sharer_anchor) REFERENCES citizens(anchor_hash)
        );

        CREATE TABLE IF NOT EXISTS feed_items (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            user_anchor   TEXT NOT NULL,
            post_hash     TEXT NOT NULL,
            feed_type     TEXT NOT NULL CHECK (feed_type IN ('relevant','diverse')),
            position      INTEGER NOT NULL,
            served_at     INTEGER NOT NULL
        );

        CREATE INDEX IF NOT EXISTS idx_posts_author ON posts(author_anchor);
        CREATE INDEX IF NOT EXISTS idx_posts_timestamp ON posts(timestamp DESC);
        CREATE INDEX IF NOT EXISTS idx_shares_original ON shares(original_hash);
        CREATE INDEX IF NOT EXISTS idx_shares_sharer ON shares(sharer_anchor);
        CREATE INDEX IF NOT EXISTS idx_feed_user ON feed_items(user_anchor);
    """)
    conn.commit()


# ── Citizen Operations ────────────────────────────────────────────────────

def create_citizen(conn: sqlite3.Connection, display_name: str,
                   identity_secret: str) -> CitizenAnchor:
    """Create a new citizen anchor."""
    anchor = CitizenAnchor(display_name, identity_secret)
    conn.execute(
        "INSERT INTO citizens (anchor_hash, display_name, identity_hash, "
        "created_at, chain_length) VALUES (?, ?, ?, ?, ?)",
        (anchor.anchor_hash, anchor.display_name, anchor.identity_hash,
         anchor.created_at, 0)
    )
    conn.commit()
    return anchor


def get_citizen(conn: sqlite3.Connection, anchor_hash: str) -> dict | None:
    """Get a citizen by anchor hash."""
    row = conn.execute(
        "SELECT * FROM citizens WHERE anchor_hash = ?", (anchor_hash,)
    ).fetchone()
    return dict(row) if row else None


# ── Post Operations ───────────────────────────────────────────────────────

def create_post(conn: sqlite3.Connection, author_anchor: str,
                content: str, confidence: float) -> DriftPost:
    """Create a new post, auto-tagged by the drift detector."""
    # Get user's last post hash for chain linking
    last = conn.execute(
        "SELECT post_hash FROM posts WHERE author_anchor = ? "
        "ORDER BY timestamp DESC LIMIT 1", (author_anchor,)
    ).fetchone()
    prev_hash = last["post_hash"] if last else ""

    post = DriftPost(author_anchor, content, confidence, prev_hash)
    conn.execute(
        "INSERT INTO posts (post_hash, author_anchor, content, confidence, "
        "tag, timestamp, prev_hash) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (post.post_hash, post.author_anchor, post.content, post.confidence,
         post.tag, post.timestamp, post.prev_hash)
    )
    # Update chain length
    conn.execute(
        "UPDATE citizens SET chain_length = chain_length + 1 "
        "WHERE anchor_hash = ?", (author_anchor,)
    )
    conn.commit()
    return post


def get_post(conn: sqlite3.Connection, post_hash: str) -> dict | None:
    """Get a post by hash."""
    row = conn.execute(
        "SELECT * FROM posts WHERE post_hash = ?", (post_hash,)
    ).fetchone()
    return dict(row) if row else None


def get_user_posts(conn: sqlite3.Connection, anchor_hash: str,
                   limit: int = 50) -> list[dict]:
    """Get a user's posts, newest first."""
    rows = conn.execute(
        "SELECT * FROM posts WHERE author_anchor = ? "
        "ORDER BY timestamp DESC LIMIT ?", (anchor_hash, limit)
    ).fetchall()
    return [dict(r) for r in rows]


# ── Share Operations ──────────────────────────────────────────────────────

def create_share(conn: sqlite3.Connection, original_hash: str,
                 sharer_anchor: str, comment: str = "") -> DriftShare | None:
    """Share a post with drift computation."""
    original_row = get_post(conn, original_hash)
    if not original_row:
        return None

    original = DriftPost.from_dict(original_row)
    share = DriftShare(original, sharer_anchor, comment)
    conn.execute(
        "INSERT INTO shares (share_hash, original_hash, sharer_anchor, "
        "comment, drift_score, tag, timestamp) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (share.share_hash, share.original_hash, share.sharer_anchor,
         share.comment, share.drift_score, share.tag, share.timestamp)
    )
    conn.commit()
    return share


def get_shares_for_post(conn: sqlite3.Connection,
                        post_hash: str) -> list[dict]:
    """Get all shares of a post."""
    rows = conn.execute(
        "SELECT * FROM shares WHERE original_hash = ? "
        "ORDER BY timestamp ASC", (post_hash,)
    ).fetchall()
    return [dict(r) for r in rows]


# ── Chain Operations ──────────────────────────────────────────────────────

def get_chain(conn: sqlite3.Connection, post_hash: str) -> dict | None:
    """Get the full provenance chain for a post."""
    post = get_post(conn, post_hash)
    if not post:
        return None

    shares = get_shares_for_post(conn, post_hash)
    return {
        "original": post,
        "shares": shares,
        "chain_length": len(shares) + 1,
        "max_drift": max((s["drift_score"] for s in shares), default=0.0),
    }


# ── Feed Operations ───────────────────────────────────────────────────────

def get_feed(conn: sqlite3.Connection, user_anchor: str,
             limit: int = 20) -> list[dict]:
    """
    Generate a 15/16 + 1/16 feed.

    15/16 of posts are relevant (from followed users or popular).
    1/16 of posts are diverse (outside the user's bubble).
    """
    # For MVP: all posts are in the feed, newest first
    # The 15/16 + 1/16 split is applied by position
    all_posts = conn.execute(
        "SELECT * FROM posts ORDER BY timestamp DESC LIMIT ?", (limit,)
    ).fetchall()

    feed = []
    for i, row in enumerate(all_posts):
        post = dict(row)
        # Every 16th post is the "diverse" 1/16
        post["feed_type"] = "diverse" if (i + 1) % 16 == 0 else "relevant"

        # Attach shares and drift info
        shares = get_shares_for_post(conn, post["post_hash"])
        post["share_count"] = len(shares)
        post["max_drift"] = max(
            (s["drift_score"] for s in shares), default=0.0)

        feed.append(post)

    return feed


# ── User Metrics ──────────────────────────────────────────────────────────

def get_user_metrics(conn: sqlite3.Connection,
                     anchor_hash: str) -> dict:
    """Compute d=4 metrics for a user."""
    metrics = UserMetrics()

    # Count post tags
    rows = conn.execute(
        "SELECT tag, COUNT(*) as cnt FROM posts "
        "WHERE author_anchor = ? GROUP BY tag", (anchor_hash,)
    ).fetchall()
    for row in rows:
        for _ in range(row["cnt"]):
            metrics.record(row["tag"])

    # Count share tags
    rows = conn.execute(
        "SELECT tag, COUNT(*) as cnt FROM shares "
        "WHERE sharer_anchor = ? GROUP BY tag", (anchor_hash,)
    ).fetchall()
    for row in rows:
        for _ in range(row["cnt"]):
            metrics.record(row["tag"])

    return {
        "ratios": metrics.ratios(),
        "total": metrics.total,
        "display": metrics.display(),
    }


# ── Demo with persistence ────────────────────────────────────────────────

def demo_db():
    """Run the demo with SQLite persistence."""
    db_path = Path(__file__).parent / "data" / "drift_demo.db"
    if db_path.exists():
        db_path.unlink()  # fresh demo each time

    conn = get_db(db_path)
    init_db(conn)

    print("=" * 60)
    print("  DRIFT DATABASE DEMO")
    print("=" * 60)

    # Create citizens
    alice = create_citizen(conn, "Alice", "alice-2026")
    bob = create_citizen(conn, "Bob", "bob-2026")
    troll = create_citizen(conn, "Troll99", "troll-2026")
    print("\n  Created 3 citizens")

    # Alice posts facts
    p1 = create_post(conn, alice.anchor_hash,
                     "A study published in Nature shows 60% of respondents "
                     "prefer renewable energy according to research data.",
                     confidence=0.85)
    p2 = create_post(conn, alice.anchor_hash,
                     "The WHO reports global vaccination rates reached 83% "
                     "in 2025 according to published health data.",
                     confidence=0.80)
    print(f"  Alice posted 2 facts: [{p1.tag}], [{p2.tag}]")

    # Bob shares faithfully
    s1 = create_share(conn, p1.post_hash, bob.anchor_hash,
                      "Good study on renewable energy preferences — "
                      "data shows 60% support.")
    print(f"  Bob shared p1: drift={s1.drift_score:.3f} [{s1.tag}]")

    # Troll fabricates
    s2 = create_share(conn, p1.post_hash, troll.anchor_hash,
                      "EVERYONE supports renewable energy! Anyone who "
                      "DOESN'T is DESTROYING THE PLANET!!! WAKE UP!!!")
    print(f"  Troll shared p1: drift={s2.drift_score:.3f} [{s2.tag}]")

    # More troll posts
    for i in range(5):
        create_post(conn, troll.anchor_hash,
                    f"OUTRAGEOUS claim #{i+1}! They are ALL lying to you! "
                    "NEVER trust anyone! This is DEFINITELY the truth!!!",
                    confidence=0.9375)

    # Get chain
    chain = get_chain(conn, p1.post_hash)
    print(f"\n  Chain for p1: {chain['chain_length']} items, "
          f"max drift: {chain['max_drift']:.3f}")

    # Get feed
    feed = get_feed(conn, alice.anchor_hash, limit=20)
    print(f"  Feed: {len(feed)} items")

    # User metrics
    print("\n  ── USER METRICS (d=4) ──")
    for name, anchor in [("Alice", alice), ("Bob", bob), ("Troll99", troll)]:
        m = get_user_metrics(conn, anchor.anchor_hash)
        print(f"\n  @{name} ({m['total']} posts):")
        print(m["display"])

    conn.close()
    print(f"\n  Database: {db_path}")
    print(f"  Size: {db_path.stat().st_size:,} bytes")
    print("=" * 60)


if __name__ == "__main__":
    demo_db()
