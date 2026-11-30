"""Prepare the V2 OpenAPI export for the public docs site.

Run after replacing api-reference/v2/openapi.json with a new export:

    python scripts/prepare-v2-spec.py

The script is safe to run more than once. It:
- sets the absolute production server URL so the API playground works
- deletes staff-only operations, so they don't appear on the site or in
  this public repo
"""

import json
import sys
from pathlib import Path

SPEC = Path(__file__).resolve().parent.parent / "api-reference" / "v2" / "openapi.json"
SERVER_URL = "https://api.windermere.com/v2/api"

# (method, path) pairs that are staff-only and must not appear on the public site.
EXCLUDED = {
    # Service metadata and health checks
    ("get", "/openapi.json"),
    ("get", "/healthz"),
    ("get", "/readyz"),
    # Do-not-contact list
    ("get", "/dnc"),
    ("post", "/dnc"),
    ("post", "/dnc/bulk"),
    ("delete", "/dnc/{id}"),
    # Archetype assessments
    ("get", "/agents/{id}/archetype-assessments"),
    ("post", "/agents/{id}/archetype-assessments"),
    ("get", "/archetype-assessments"),
    ("post", "/archetype-assessments/score"),
    # Office WOBO
    ("get", "/offices/{id}/wobo/eligible"),
    ("put", "/offices/{id}/wobo/exclusions/{agentId}"),
    ("delete", "/offices/{id}/wobo/exclusions/{agentId}"),
    # Delegate grants
    ("get", "/agents/{id}/delegates"),
    ("post", "/agents/{id}/delegates/grants"),
    ("post", "/agents/{id}/delegates/requests"),
    ("post", "/agents/{id}/delegates/requests/{grantId}/approve"),
    ("post", "/agents/{id}/delegates/requests/{grantId}/deny"),
    ("delete", "/agents/{id}/delegates/{grantId}"),
    # Consent and terms-of-service records
    ("post", "/agents/{id}/accept-tos"),
    ("post", "/agents/{id}/sms-consent"),
    ("get", "/agents/{id}/sms-consent/history"),
    ("post", "/offices/{id}/shared-inbox-consent"),
    # Bulk create and reassign
    ("post", "/agents/bulk"),
    ("post", "/agents/bulk-reassign"),
    ("post", "/regions/bulk"),
    ("post", "/brokerages/bulk"),
    ("post", "/offices/bulk"),
    ("post", "/teams/bulk"),
    # Hard and soft deletes of core records
    ("delete", "/agents/{id}"),
    ("delete", "/regions/{id}"),
    ("delete", "/brokerages/{id}"),
    ("delete", "/offices/{id}"),
    ("delete", "/teams/{id}"),
}


def main() -> int:
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    spec["servers"] = [{"url": SERVER_URL}]

    # Delete excluded operations outright, so they never appear in the public repo.
    paths = spec.get("paths", {})
    removed = 0
    for method, path in EXCLUDED:
        ops = paths.get(path)
        if ops and method in ops:
            del ops[method]
            removed += 1
            if not any(m in ops for m in ("get", "post", "put", "patch", "delete")):
                del paths[path]

    SPEC.write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Removed {removed} staff-only operations; server set to {SERVER_URL}")
    if 0 < removed < len(EXCLUDED):
        print(
            f"note: {len(EXCLUDED) - removed} listed operations weren't in this export. "
            "Check for renamed endpoints.",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
