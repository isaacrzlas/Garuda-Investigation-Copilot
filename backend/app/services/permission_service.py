ROLE_PERMISSIONS: dict[str, set[str]] = {
    "Super Administrator": {
        "cases:read",
        "analytics:read",
        "copilot:use",
        "network:read",
        "reports:export",
        "users:manage",
        "audit:read",
        "predictions:read",
    },
    "Police Administrator": {
        "cases:read",
        "analytics:read",
        "copilot:use",
        "network:read",
        "reports:export",
        "audit:read",
        "predictions:read",
    },
    "Investigating Officer": {
        "cases:read",
        "analytics:read",
        "copilot:use",
        "network:read",
        "reports:export",
        "predictions:read",
    },
    "Analyst": {
        "cases:read",
        "analytics:read",
        "copilot:use",
        "network:read",
        "reports:export",
        "predictions:read",
    },
    "Field Officer": {"cases:read", "copilot:use"},
    "Read-Only User": {"cases:read", "analytics:read"},
}


def permissions_for_role(role: str) -> list[str]:
    return sorted(ROLE_PERMISSIONS.get(role, set()))


def role_has_permission(role: str, permission: str) -> bool:
    return permission in ROLE_PERMISSIONS.get(role, set())
