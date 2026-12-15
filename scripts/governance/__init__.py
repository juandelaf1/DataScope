"""Source governance primitives for DataScope.

The package is deliberately small: one permission gate, one legacy-path guard and
plain-Python audit records. It does not replace the source registry and it does
not grant any source rights by itself.
"""

from .permissions import (
    AccessDecision,
    Permission,
    PermissionDenied,
    PermissionGate,
    RegistryError,
    SourcePolicy,
    load_registry,
)

__all__ = [
    "AccessDecision",
    "Permission",
    "PermissionDenied",
    "PermissionGate",
    "RegistryError",
    "SourcePolicy",
    "load_registry",
]
