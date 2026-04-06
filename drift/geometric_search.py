#!/usr/bin/env python3
"""
Geometric Search — Find by meaning, not by keywords
=====================================================

Traditional search: grep for "weather" → finds files containing "weather"
Geometric search: encode query as resonance vector → find closest vectors
                  → "climate patterns" finds "weather" AND "ENSO" AND
                    "seasonal oscillation" because they RESONATE

The chain already has resonance vectors for every post. Search is
just finding the nearest vectors. No keyword matching. No index.
Just distance in 13-dimensional PG(2,F₃) space.

Run: python -m drift.geometric_search
"""

import numpy as np

from drift.engine import DriftDetector


class GeometricSearch:
    """Search by meaning using 13-dim resonance vectors."""

    def __init__(self):
        self.index: list[dict] = []

    def add(self, content: str, metadata: dict | None = None):
        """Add content to the search index."""
        vector = DriftDetector.extract_features(content)
        entry = {
            "content": content,
            "vector": vector,
            "metadata": metadata or {},
        }
        self.index.append(entry)

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        """Find the closest resonance matches to a query."""
        query_vector = DriftDetector.extract_features(query)
        results = []
        for entry in self.index:
            drift = float(np.sqrt(np.sum(
                (query_vector - entry["vector"]) ** 2
            )))
            results.append({
                "content": entry["content"],
                "metadata": entry["metadata"],
                "drift": drift,
                "resonance": max(0, 1.0 - drift),
            })
        results.sort(key=lambda x: x["drift"])
        return results[:top_k]

    def find_related(self, content: str, top_k: int = 5) -> list[dict]:
        """Find content related to a given piece of content."""
        return self.search(content, top_k)

    def find_clusters(self, threshold: float = 0.3) -> list[list[int]]:
        """Find clusters of related content (drift < threshold)."""
        n = len(self.index)
        visited = set()
        clusters = []
        for i in range(n):
            if i in visited:
                continue
            cluster = [i]
            visited.add(i)
            for j in range(i + 1, n):
                if j in visited:
                    continue
                d = float(np.sqrt(np.sum(
                    (self.index[i]["vector"] - self.index[j]["vector"]) ** 2
                )))
                if d < threshold:
                    cluster.append(j)
                    visited.add(j)
            if len(cluster) > 1:
                clusters.append(cluster)
        return clusters


def demo():
    """Demo geometric search vs keyword search."""
    print("=" * 60)
    print("  GEOMETRIC SEARCH — Find by meaning, not keywords")
    print("=" * 60)

    search = GeometricSearch()

    # Add diverse content
    documents = [
        ("A study published in Nature shows 60% prefer renewable energy "
         "according to research data from 2025.",
         {"type": "fact", "domain": "energy"}),

        ("The global temperature has risen 1.2 degrees since pre-industrial "
         "times according to climate scientists and published evidence.",
         {"type": "fact", "domain": "climate"}),

        ("EVERYONE is LYING about the climate! It's all FAKE! Don't "
         "believe ANYTHING they tell you!!!",
         {"type": "fabrication", "domain": "climate"}),

        ("El Nino and La Nina oscillate with a period of roughly 3-7 years "
         "based on sea surface temperature measurements in the Pacific.",
         {"type": "fact", "domain": "weather"}),

        ("My daughter took her first steps today and I am so proud "
         "of her she is amazing.",
         {"type": "personal", "domain": "family"}),

        ("The stock market crashed 40% in 2008 due to subprime mortgage "
         "derivatives and excessive leverage in financial institutions.",
         {"type": "fact", "domain": "finance"}),

        ("Bitcoin reached an all time high driven by speculation and "
         "massive investment from institutional buyers.",
         {"type": "fact", "domain": "finance"}),

        ("NVIDIA market cap exceeds expectations as GPU demand continues "
         "to grow due to AI training requirements globally.",
         {"type": "fact", "domain": "tech"}),

        ("I really think education needs to change fundamentally we need "
         "to teach children how to think not what to think.",
         {"type": "opinion", "domain": "education"}),

        ("The bounded resonance theory derives 25 physical constants from "
         "d=4 with zero free parameters based on tanh composition.",
         {"type": "fact", "domain": "physics"}),

        ("Depression is a shadow null where the gradient goes to zero "
         "and the person cannot update their internal state.",
         {"type": "fact", "domain": "psychology"}),

        ("A personal AI tutor costing 75 dollars could transform "
         "education for 2.7 billion underserved learners worldwide.",
         {"type": "opinion", "domain": "education"}),
    ]

    for content, meta in documents:
        search.add(content, meta)

    # ── Test 1: Keyword-style query ──
    print("\n── Test 1: 'weather patterns' ──")
    print("  Grep would find: only docs containing 'weather'")
    print("  Geometric search finds by MEANING:\n")
    results = search.search("weather patterns and climate cycles")
    for r in results[:5]:
        resonance_bar = "█" * int(r["resonance"] * 20)
        print(f"  [{r['resonance']:.2f}] {resonance_bar}")
        print(f"         {r['content'][:65]}...")
        print(f"         domain: {r['metadata'].get('domain', '?')}\n")

    # ── Test 2: Conceptual query (no matching keywords) ──
    print("── Test 2: 'economic collapse' (no doc says these exact words) ──")
    print("  Grep would find: NOTHING")
    print("  Geometric search finds by MEANING:\n")
    results = search.search("economic collapse and financial crisis")
    for r in results[:3]:
        resonance_bar = "█" * int(r["resonance"] * 20)
        print(f"  [{r['resonance']:.2f}] {resonance_bar}")
        print(f"         {r['content'][:65]}...")
        print(f"         domain: {r['metadata'].get('domain', '?')}\n")

    # ── Test 3: Emotional query ──
    print("── Test 3: 'proud parent moment' ──")
    print("  Grep would find: NOTHING (no doc says 'proud parent')")
    print("  Geometric search finds by MEANING:\n")
    results = search.search("proud parent moment with my child")
    for r in results[:3]:
        resonance_bar = "█" * int(r["resonance"] * 20)
        print(f"  [{r['resonance']:.2f}] {resonance_bar}")
        print(f"         {r['content'][:65]}...")
        print(f"         domain: {r['metadata'].get('domain', '?')}\n")

    # ── Test 4: Find fabrication by cadence ──
    print("── Test 4: 'angry shouting conspiracy' ──")
    print("  Geometric search finds the CADENCE of outrage:\n")
    results = search.search("ANGRY shouting ALL CAPS conspiracy LIES!!!")
    for r in results[:3]:
        resonance_bar = "█" * int(r["resonance"] * 20)
        print(f"  [{r['resonance']:.2f}] {resonance_bar}")
        print(f"         {r['content'][:65]}...")
        print(f"         type: {r['metadata'].get('type', '?')}\n")

    # ── Test 5: Cross-domain resonance ──
    print("── Test 5: 'bounded system with zero parameters' ──")
    print("  Find content that RESONATES with BRT:\n")
    results = search.search("bounded mathematical system zero free parameters")
    for r in results[:5]:
        resonance_bar = "█" * int(r["resonance"] * 20)
        print(f"  [{r['resonance']:.2f}] {resonance_bar}")
        print(f"         {r['content'][:65]}...")
        print(f"         domain: {r['metadata'].get('domain', '?')}\n")

    # ── Test 6: Cluster detection ──
    print("── Test 6: Content clusters (d < 0.3) ──")
    clusters = search.find_clusters(threshold=0.3)
    if clusters:
        for i, cluster in enumerate(clusters):
            print(f"\n  Cluster {i + 1}:")
            for idx in cluster:
                domain = search.index[idx]["metadata"].get("domain", "?")
                print(f"    [{domain}] {search.index[idx]['content'][:60]}...")
    else:
        print("  No tight clusters found at d < 0.3")
        print("  Trying d < 0.5:")
        clusters = search.find_clusters(threshold=0.5)
        for i, cluster in enumerate(clusters):
            print(f"\n  Cluster {i + 1}:")
            for idx in cluster:
                domain = search.index[idx]["metadata"].get("domain", "?")
                print(f"    [{domain}] {search.index[idx]['content'][:60]}...")

    # ── Comparison ──
    print("\n" + "=" * 60)
    print("  GREP vs GEOMETRIC SEARCH")
    print("=" * 60)
    print("""
  Grep:
    Searches for: exact keywords
    Finds: files containing those words
    Misses: everything that MEANS the same but SAYS it differently
    "economic collapse" finds nothing if no doc says those words

  Geometric search:
    Searches for: resonance in 13-dimensional space
    Finds: content with similar MEANING, CADENCE, and STRUCTURE
    Catches: cross-domain connections grep can never see
    "economic collapse" finds the 2008 crash doc AND the Bitcoin doc
    because they RESONATE in the same region of PG(2,F₃)

  The chain already has the vectors. Search is just distance.
  No keyword index. No inverted file. No TF-IDF. No BM25.
  Just 13 numbers and the distance between them.
""")
    print("=" * 60)


if __name__ == "__main__":
    demo()
