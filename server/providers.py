#!/usr/bin/env python3
"""
providers.py — BRT Model Provider Registry

Routes generation requests to any running BRT LAN server.
NO OpenAI format. BRT-native glyph protocol only.

Each provider is a lan_serve.py instance running somewhere on the LAN.
This registry discovers, health-checks, and routes to them.

USAGE
-----
    # As library (from orchestrator/agents):
    from server.providers import Registry
    reg = Registry()
    reg.add("wizard-13b", "http://192.168.1.100:5000")
    reg.add("mistral-7b", "http://192.168.1.100:5001")
    result = reg.generate("wizard-13b", "What is tanh?")
    result = reg.absorb("wizard-13b")  # BRT truth gate

    # As CLI:
    python server/providers.py scan              # discover LAN servers
    python server/providers.py status            # show all registered
    python server/providers.py absorb --all      # absorption test all

Author: Claude (Opus 4.6)
Date: 2026-03-17
"""

import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

REGISTRY_PATH = Path(__file__).parent / "providers.json"
DEFAULT_TIMEOUT = 120


class Provider:
    """A single BRT LAN model server."""

    __slots__ = ("name", "url", "model_id", "status", "last_check", "absorption")

    def __init__(self, name, url, model_id=None):
        self.name = name
        self.url = url.rstrip("/")
        self.model_id = model_id
        self.status = "unknown"
        self.last_check = None
        self.absorption = None

    def health(self):
        """Check if the server is alive."""
        try:
            req = urllib.request.urlopen(
                f"{self.url}/health", timeout=5
            )
            data = json.loads(req.read().decode())
            self.status = "alive" if data.get("status") == "ok" else "error"
        except Exception:
            self.status = "dead"
        self.last_check = datetime.now(timezone.utc).isoformat()
        return self.status == "alive"

    def get_status(self):
        """Get model info from the server."""
        try:
            req = urllib.request.urlopen(
                f"{self.url}/status", timeout=10
            )
            data = json.loads(req.read().decode())
            self.model_id = data.get("model", self.model_id)
            return data
        except Exception as e:
            return {"error": str(e)}

    def generate(self, prompt, max_tokens=2048, temperature=0.1):
        """Send generation request."""
        payload = json.dumps({
            "prompt": prompt,
            "max_tokens": max_tokens,
            "temperature": temperature,
        }).encode()
        req = urllib.request.Request(
            f"{self.url}/generate",
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=DEFAULT_TIMEOUT) as resp:
            return json.loads(resp.read().decode())

    def glyph_query(self, glyph, question="", context=""):
        """Send glyph-context query."""
        payload = json.dumps({
            "glyph": glyph,
            "question": question,
            "context": context,
        }).encode()
        req = urllib.request.Request(
            f"{self.url}/glyph",
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=DEFAULT_TIMEOUT) as resp:
            return json.loads(resp.read().decode())

    def absorb(self):
        """Run BRT absorption test."""
        try:
            req = urllib.request.urlopen(
                f"{self.url}/absorb", timeout=300
            )
            data = json.loads(req.read().decode())
            self.absorption = data
            return data
        except Exception as e:
            return {"error": str(e)}

    def to_dict(self):
        return {
            "name": self.name,
            "url": self.url,
            "model_id": self.model_id,
            "status": self.status,
            "last_check": self.last_check,
        }


class Registry:
    """Registry of BRT LAN model providers."""

    def __init__(self, path=None):
        self.path = Path(path) if path else REGISTRY_PATH
        self.providers = {}
        self._load()

    def _load(self):
        """Load registry from disk."""
        if self.path.exists():
            with open(self.path) as f:
                data = json.load(f)
            for entry in data.get("providers", []):
                p = Provider(entry["name"], entry["url"], entry.get("model_id"))
                p.status = entry.get("status", "unknown")
                p.last_check = entry.get("last_check")
                self.providers[p.name] = p

    def _save(self):
        """Persist registry to disk."""
        data = {
            "updated": datetime.now(timezone.utc).isoformat(),
            "providers": [p.to_dict() for p in self.providers.values()],
        }
        with open(self.path, "w") as f:
            json.dump(data, f, indent=2)

    def add(self, name, url, model_id=None):
        """Register a provider."""
        p = Provider(name, url, model_id)
        p.health()
        if p.status == "alive":
            info = p.get_status()
            p.model_id = info.get("model", model_id)
        self.providers[name] = p
        self._save()
        return p

    def remove(self, name):
        """Unregister a provider."""
        self.providers.pop(name, None)
        self._save()

    def get(self, name):
        """Get a provider by name."""
        return self.providers.get(name)

    def list_alive(self):
        """Return all alive providers."""
        return [p for p in self.providers.values() if p.status == "alive"]

    def health_check_all(self):
        """Health-check all registered providers."""
        for p in self.providers.values():
            p.health()
        self._save()

    def scan_lan(self, port=5000, subnet=None):
        """Scan LAN for BRT servers on the given port.

        Quick scan: tries common LAN subnets.
        """
        import socket

        if subnet is None:
            # Detect local subnet
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                s.connect(("8.8.8.8", 80))
                local_ip = s.getsockname()[0]
                s.close()
                prefix = ".".join(local_ip.split(".")[:3])
            except Exception:
                prefix = "192.168.1"
        else:
            prefix = subnet

        found = []
        print(f"Scanning {prefix}.1-254 on port {port}...")
        for i in range(1, 255):
            ip = f"{prefix}.{i}"
            url = f"http://{ip}:{port}"
            try:
                req = urllib.request.urlopen(
                    f"{url}/health", timeout=0.5
                )
                data = json.loads(req.read().decode())
                if data.get("status") == "ok":
                    # Get model info
                    info_req = urllib.request.urlopen(
                        f"{url}/status", timeout=2
                    )
                    info = json.loads(info_req.read().decode())
                    model_id = info.get("model", "unknown")
                    name = model_id.split("/")[-1].lower().replace("-", "_")
                    found.append({"name": name, "url": url, "model_id": model_id})
                    print(f"  FOUND: {url} — {model_id}")
            except Exception:
                pass

        # Also check localhost
        for p in [5000, 5001, 5002]:
            url = f"http://localhost:{p}"
            try:
                req = urllib.request.urlopen(
                    f"{url}/health", timeout=0.5
                )
                data = json.loads(req.read().decode())
                if data.get("status") == "ok":
                    info_req = urllib.request.urlopen(
                        f"{url}/status", timeout=2
                    )
                    info = json.loads(info_req.read().decode())
                    model_id = info.get("model", "unknown")
                    name = model_id.split("/")[-1].lower().replace("-", "_")
                    found.append({"name": name, "url": url, "model_id": model_id})
                    print(f"  FOUND: {url} — {model_id}")
            except Exception:
                pass

        # Register found servers
        for entry in found:
            self.add(entry["name"], entry["url"], entry["model_id"])

        print(f"\n{len(found)} server(s) found")
        return found

    def generate(self, provider_name, prompt, **kwargs):
        """Generate via a named provider."""
        p = self.providers.get(provider_name)
        if not p:
            raise KeyError(f"Provider '{provider_name}' not registered")
        return p.generate(prompt, **kwargs)

    def glyph_query(self, provider_name, glyph, **kwargs):
        """Glyph query via a named provider."""
        p = self.providers.get(provider_name)
        if not p:
            raise KeyError(f"Provider '{provider_name}' not registered")
        return p.glyph_query(glyph, **kwargs)

    def absorb_all(self):
        """Run BRT absorption on all alive providers."""
        results = {}
        for p in self.list_alive():
            print(f"\nAbsorbing {p.name} ({p.model_id})...")
            result = p.absorb()
            results[p.name] = result
            verdict = result.get("verdict", "ERROR")
            pass_count = result.get("pass_count", 0)
            total = result.get("total_checks", 0)
            print(f"  {verdict}: {pass_count}/{total}")
        return results


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python server/providers.py scan [--port 5000]")
        print("  python server/providers.py status")
        print("  python server/providers.py add <name> <url>")
        print("  python server/providers.py remove <name>")
        print("  python server/providers.py absorb [--all | <name>]")
        print("  python server/providers.py generate <name> <prompt>")
        sys.exit(0)

    cmd = sys.argv[1]
    reg = Registry()

    if cmd == "scan":
        port = 5000
        if "--port" in sys.argv:
            idx = sys.argv.index("--port")
            port = int(sys.argv[idx + 1])
        reg.scan_lan(port=port)

    elif cmd == "status":
        reg.health_check_all()
        if not reg.providers:
            print("No providers registered. Run: python server/providers.py scan")
            return
        print(f"\n{'Name':<20} {'URL':<30} {'Model':<35} {'Status':<8}")
        print("-" * 93)
        for p in reg.providers.values():
            print(f"{p.name:<20} {p.url:<30} {(p.model_id or '?'):<35} {p.status:<8}")

    elif cmd == "add":
        if len(sys.argv) < 4:
            print("Usage: python server/providers.py add <name> <url>")
            sys.exit(1)
        name, url = sys.argv[2], sys.argv[3]
        p = reg.add(name, url)
        print(f"Added {name}: {p.status} ({p.model_id})")

    elif cmd == "remove":
        if len(sys.argv) < 3:
            print("Usage: python server/providers.py remove <name>")
            sys.exit(1)
        reg.remove(sys.argv[2])
        print(f"Removed {sys.argv[2]}")

    elif cmd == "absorb":
        if "--all" in sys.argv:
            reg.health_check_all()
            reg.absorb_all()
        elif len(sys.argv) >= 3:
            name = sys.argv[2]
            p = reg.get(name)
            if not p:
                print(f"Provider '{name}' not found")
                sys.exit(1)
            result = p.absorb()
            print(json.dumps(result, indent=2))
        else:
            print("Usage: python server/providers.py absorb [--all | <name>]")

    elif cmd == "generate":
        if len(sys.argv) < 4:
            print("Usage: python server/providers.py generate <name> <prompt>")
            sys.exit(1)
        name = sys.argv[2]
        prompt = " ".join(sys.argv[3:])
        result = reg.generate(name, prompt)
        print(result.get("text", json.dumps(result, indent=2)))

    else:
        print(f"Unknown command: {cmd}")
        sys.exit(1)


if __name__ == "__main__":
    main()
