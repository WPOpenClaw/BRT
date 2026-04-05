#!/usr/bin/env python3
"""
Drift API Server — lightweight Python HTTP API
================================================

Endpoints:
  POST   /api/anchor       — create citizen anchor
  POST   /api/post         — create post (text + confidence)
  POST   /api/share        — share with drift computation
  GET    /api/feed          — 15/16 + 1/16 feed
  GET    /api/chain/<hash>  — full provenance chain
  GET    /api/profile/<hash> — user profile + d=4 metrics
  GET    /api/health        — server status

Run: python -m drift.server.app
"""

import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

from drift.database import (
    get_db, init_db, create_citizen, get_citizen,
    create_post, get_post, get_user_posts,
    create_share, get_shares_for_post,
    get_chain, get_feed, get_user_metrics,
)

PORT = 3002  # separate from BRT's Express server on 3001


class DriftHandler(BaseHTTPRequestHandler):
    """HTTP request handler for the Drift API."""

    def _send_json(self, data, status=200):
        """Send a JSON response."""
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods",
                         "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8"))

    def _read_body(self) -> dict:
        """Read JSON body from POST request."""
        length = int(self.headers.get("Content-Length", 0))
        if length == 0:
            return {}
        body = self.rfile.read(length)
        return json.loads(body.decode("utf-8"))

    def do_OPTIONS(self):
        """Handle CORS preflight."""
        self._send_json({})

    def do_GET(self):
        """Handle GET requests."""
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/")
        conn = get_db()

        if path == "/api/health":
            self._send_json({
                "status": "ok",
                "platform": "Drift",
                "tagline": "Not blocked. Not boosted. Just tagged.",
            })

        elif path == "/api/feed":
            params = parse_qs(parsed.query)
            user = params.get("user", [""])[0]
            limit = int(params.get("limit", ["20"])[0])
            feed = get_feed(conn, user, limit)
            self._send_json({"feed": feed, "count": len(feed)})

        elif path.startswith("/api/chain/"):
            post_hash = path.split("/api/chain/")[1]
            chain = get_chain(conn, post_hash)
            if chain:
                self._send_json(chain)
            else:
                self._send_json({"error": "post not found"}, 404)

        elif path.startswith("/api/profile/"):
            anchor_hash = path.split("/api/profile/")[1]
            citizen = get_citizen(conn, anchor_hash)
            if citizen:
                metrics = get_user_metrics(conn, anchor_hash)
                posts = get_user_posts(conn, anchor_hash)
                self._send_json({
                    "citizen": citizen,
                    "metrics": metrics["ratios"],
                    "total_posts": metrics["total"],
                    "posts": posts,
                })
            else:
                self._send_json({"error": "citizen not found"}, 404)

        elif path.startswith("/api/post/"):
            post_hash = path.split("/api/post/")[1]
            post = get_post(conn, post_hash)
            if post:
                shares = get_shares_for_post(conn, post_hash)
                post["shares"] = shares
                self._send_json(post)
            else:
                self._send_json({"error": "post not found"}, 404)

        else:
            self._send_json({"error": "not found"}, 404)

        conn.close()

    def do_POST(self):
        """Handle POST requests."""
        path = urlparse(self.path).path.rstrip("/")
        body = self._read_body()
        conn = get_db()

        if path == "/api/anchor":
            name = body.get("display_name", "")
            secret = body.get("identity_secret", "")
            if not name or not secret:
                self._send_json(
                    {"error": "display_name and identity_secret required"},
                    400)
            else:
                anchor = create_citizen(conn, name, secret)
                self._send_json(anchor.to_dict(), 201)

        elif path == "/api/post":
            author = body.get("author_anchor", "")
            content = body.get("content", "")
            confidence = float(body.get("confidence", 0.5))
            if not author or not content:
                self._send_json(
                    {"error": "author_anchor and content required"}, 400)
            else:
                post = create_post(conn, author, content, confidence)
                self._send_json(post.to_dict(), 201)

        elif path == "/api/share":
            original = body.get("original_hash", "")
            sharer = body.get("sharer_anchor", "")
            comment = body.get("comment", "")
            if not original or not sharer:
                self._send_json(
                    {"error": "original_hash and sharer_anchor required"},
                    400)
            else:
                share = create_share(conn, original, sharer, comment)
                if share:
                    self._send_json(share.to_dict(), 201)
                else:
                    self._send_json(
                        {"error": "original post not found"}, 404)

        else:
            self._send_json({"error": "not found"}, 404)

        conn.close()

    def log_message(self, fmt, *args):
        """Cleaner log format."""
        print(f"  [{self.log_date_time_string()}] {args[0]}")


def run_server(port: int = PORT):
    """Start the Drift API server."""
    # Initialise database
    conn = get_db()
    init_db(conn)
    conn.close()

    server = HTTPServer(("0.0.0.0", port), DriftHandler)
    print("=" * 60)
    print("  DRIFT API SERVER")
    print("  Not blocked. Not boosted. Just tagged.")
    print(f"  http://localhost:{port}")
    print("=" * 60)
    print("  Endpoints:")
    print(f"    GET  http://localhost:{port}/api/health")
    print(f"    GET  http://localhost:{port}/api/feed")
    print(f"    GET  http://localhost:{port}/api/chain/<hash>")
    print(f"    GET  http://localhost:{port}/api/profile/<hash>")
    print(f"    POST http://localhost:{port}/api/anchor")
    print(f"    POST http://localhost:{port}/api/post")
    print(f"    POST http://localhost:{port}/api/share")
    print("=" * 60)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  Server stopped.")
        server.server_close()


if __name__ == "__main__":
    run_server()
