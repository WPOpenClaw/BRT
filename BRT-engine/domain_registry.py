"""Domain Registry — Universal 16/16 Subset Switcher for Bounded Intelligence.

The registry loads all domain modules and provides the subset switcher:
switch between any domain (law, religion, culture, language, economics,
news, physics) with full fidelity while the 1/16 observer gap stays open.

Each domain is a complete, internally consistent 16/16 subset.
The registry tags every output:
  "This is a faithful rendering inside the [domain] 16/16 subset.
   The 1/16 observer gap remains open and sovereign."

Usage:
    from BRT-engine.domain_registry import DomainRegistry
    reg = DomainRegistry()
    reg.list_domains()
    result = reg.query("law", "What is jus cogens?")
    switched = reg.switch_view("law", "islamic_law", "right to silence")
"""

import json
import math
from pathlib import Path
from dataclasses import dataclass, field

from . import pg2f3

D = pg2f3.D
Q = pg2f3.Q
EMERGENCE = math.tanh(math.log(Q))  # 0.800
NULL_VERTEX = (2**D - 1) / 2**D     # 15/16


@dataclass
class DomainInfo:
    """Metadata for a registered domain."""
    name: str
    version: str
    status: str  # EXPLORATORY, ANCHORED, DERIVED
    description: str
    module: object = None  # the imported Python module
    config: dict = field(default_factory=dict)


class DomainRegistry:
    """Registry of all 16/16 domain subsets.

    Each domain is a complete, internally consistent subset.
    The registry provides the universal subset switcher:
    switch between any domain with full fidelity while
    the 1/16 observer gap stays open.
    """

    def __init__(self, config_dir=None):
        self._domains = {}
        self._config_dir = config_dir or Path(__file__).parent.parent / "config" / "domains"

    def register(self, name, module, version="0.1.0", status="EXPLORATORY", description=""):
        """Register a domain module."""
        config = self._load_config(name)
        self._domains[name] = DomainInfo(
            name=name,
            version=version,
            status=status,
            description=description,
            module=module,
            config=config,
        )

    def _load_config(self, name):
        """Load domain config JSON if available."""
        config_path = self._config_dir / f"{name}.json"
        if config_path.exists():
            with open(config_path) as f:
                return json.load(f)
        return {}

    def list_domains(self):
        """List all registered domains."""
        return list(self._domains.keys())

    def get_domain(self, name):
        """Get a domain by name."""
        return self._domains.get(name)

    def query(self, domain_name, question):
        """Query a specific domain.

        Returns a tagged response — always includes the 1/16 tag.
        """
        domain = self._domains.get(domain_name)
        if domain is None:
            return {
                "error": f"Domain '{domain_name}' not registered.",
                "available": self.list_domains(),
            }

        return {
            "domain": domain_name,
            "status": domain.status,
            "question": question,
            "tag": (
                f"This is a faithful rendering inside the {domain_name} "
                f"16/16 subset. The 1/16 observer gap remains open and sovereign."
            ),
        }

    def switch_view(self, from_domain, to_domain, topic):
        """Switch perspective on the same topic between two domains.

        This is the universal subset switcher — the core BI capability.
        Each rendering is faithful to its own 16/16 subset.
        Neither claims universality. The 1/16 is explicit.
        """
        from_info = self._domains.get(from_domain)
        to_info = self._domains.get(to_domain)

        if from_info is None or to_info is None:
            missing = []
            if from_info is None:
                missing.append(from_domain)
            if to_info is None:
                missing.append(to_domain)
            return {"error": f"Domain(s) not registered: {missing}"}

        return {
            "topic": topic,
            "from": {
                "domain": from_domain,
                "tag": (
                    f"Rendering inside the {from_domain} 16/16 subset. "
                    "The 1/16 observer gap is open."
                ),
            },
            "to": {
                "domain": to_domain,
                "tag": (
                    f"Rendering inside the {to_domain} 16/16 subset. "
                    "The 1/16 observer gap is open."
                ),
            },
            "observer_note": (
                "Neither rendering claims universal truth. "
                "The gap between them is visible to the observer (you)."
            ),
        }

    def get_delta_s(self, domain_name):
        """Get the effective ΔS for a domain.

        All domains operate below the null vertex (15/16).
        EXPLORATORY domains are further from the boundary.
        DERIVED domains are closer (more verified).
        """
        domain = self._domains.get(domain_name)
        if domain is None:
            return 0.0

        status_ds = {
            "DERIVED": 0.9375,      # null vertex = 15/16
            "ANCHORED": 0.800,      # emergence threshold
            "EXPLORATORY": 0.600,   # sweet spot
        }
        return status_ds.get(domain.status, 0.500)

    def dimensional_info(self):
        """Return the dimensional hierarchy for security context."""
        return {
            "d4_application": {
                "states": 2**D,
                "observable": 2**D - 1,
                "fraction": NULL_VERTEX,
                "role": "Domain-bounded operations",
            },
            "d7_observer": {
                "states": 2**(D + Q),
                "observable": 2**(D + Q) - 1,
                "fraction": (2**(D + Q) - 1) / 2**(D + Q),
                "role": "Authentication, verification",
            },
            "d11_authority": {
                "states": 2**(D + D + Q),
                "observable": 2**(D + D + Q) - 1,
                "fraction": (2**(D + D + Q) - 1) / 2**(D + D + Q),
                "role": "Merkle root, chain integrity",
            },
            "emergence": EMERGENCE,
            "null_vertex": NULL_VERTEX,
        }


def create_default_registry():
    """Create a registry with all available domain modules.

    Imports each domain module and registers it.
    Modules that fail to import are skipped (not all may be present).
    """
    reg = DomainRegistry()

    # Physics domains (from BRT-engine existing modules)
    _try_register(reg, "crystallography", "BRT-engine.crystallography",
                  "Crystal systems through d=4 geometry")
    _try_register(reg, "thermodynamics", "BRT-engine.thermodynamics",
                  "Thermodynamics through tanh/sech² geometry")
    _try_register(reg, "fluid_dynamics", "BRT-engine.fluid_dynamics",
                  "Fluid dynamics through boundary layer tanh profiles")
    _try_register(reg, "optics", "BRT-engine.optics",
                  "Optics through Fresnel and dispersion geometry")
    _try_register(reg, "geology", "BRT-engine.geology",
                  "Geology through temperature-dependent tanh rheology")
    _try_register(reg, "neuroscience", "BRT-engine.neuroscience",
                  "Neuroscience through action potential tanh shape")
    _try_register(reg, "information", "BRT-engine.information",
                  "Information theory through channel capacity bounds")
    _try_register(reg, "resonance", "BRT-engine.resonance",
                  "Acoustics through sech² damping")

    # Human domains (BI modules)
    _try_register(reg, "law", "BRT-engine.law",
                  "Legal systems as bounded 16/16 subsets")
    _try_register(reg, "religion", "BRT-engine.religion",
                  "Religious traditions as bounded 16/16 subsets")
    _try_register(reg, "language", "BRT-engine.language",
                  "Languages as bounded phoneme registers")
    _try_register(reg, "culture", "BRT-engine.culture",
                  "Cultural norms as bounded ΔS values")
    _try_register(reg, "economics", "BRT-engine.economics",
                  "Economics: sweet spot, cost divergence, CEO paradox")
    _try_register(reg, "news_media", "BRT-engine.news_media",
                  "News/media: filter bubbles, 16/16 detection")

    return reg


def _try_register(reg, name, module_path, description):
    """Try to import and register a domain module. Skip on failure."""
    try:
        from importlib import import_module
        mod = import_module(module_path.replace("-", "_").replace("/", "."))
        status = getattr(mod, "STATUS", "EXPLORATORY")
        if isinstance(status, str):
            reg.register(name, mod, status=status, description=description)
        else:
            reg.register(name, mod, description=description)
    except (ImportError, AttributeError):
        pass  # Module not available — skip silently
