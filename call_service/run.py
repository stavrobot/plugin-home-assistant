#!/usr/bin/env -S uv run
# /// script
# dependencies = ["requests"]
# ///

import json
import re
import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import ha_client


def main() -> None:
    """Call a Home Assistant service to control a device or trigger an action."""
    params = json.load(sys.stdin)

    try:
        domain = params["domain"]
        service = params["service"]

        # Both values are interpolated into the request path, so a value like
        # "light/../lock" would reach an endpoint other than the domain the owner
        # approved. Only plain service identifiers are accepted.
        for name, value in (("domain", domain), ("service", service)):
            if not re.fullmatch(r"[a-z0-9_]+", value):
                json.dump(
                    {
                        "error": f"Invalid '{name}' parameter: it must contain only "
                        "lowercase letters, digits and underscores."
                    },
                    sys.stdout,
                )
                return

        body: dict = {}

        entity_id = params.get("entity_id")
        if entity_id:
            body["entity_id"] = entity_id

        data = params.get("data")
        if data:
            try:
                parsed = json.loads(data)
            except json.JSONDecodeError as error:
                json.dump({"error": f"Invalid JSON in 'data' parameter: {error}"}, sys.stdout)
                return
            body.update(parsed)

        response = ha_client.request("POST", f"/api/services/{domain}/{service}", json=body)
        json.dump({"result": response.json()}, sys.stdout)
    except (requests.HTTPError, FileNotFoundError, KeyError) as error:
        json.dump({"error": str(error)}, sys.stdout)


main()
