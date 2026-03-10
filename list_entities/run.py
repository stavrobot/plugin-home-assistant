#!/usr/bin/env -S uv run
# /// script
# dependencies = ["requests"]
# ///

import json
import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import ha_client


def main() -> None:
    """List Home Assistant entities, optionally filtered by domain."""
    params = json.load(sys.stdin)

    try:
        response = ha_client.request("GET", "/api/states")
        states = response.json()

        domain = params.get("domain")
        if domain:
            states = [s for s in states if s["entity_id"].startswith(f"{domain}.")]

        entities = [
            {
                "entity_id": s["entity_id"],
                "state": s["state"],
                "friendly_name": s.get("attributes", {}).get("friendly_name", ""),
            }
            for s in states
        ]

        json.dump({"entities": entities}, sys.stdout)
    except (requests.HTTPError, FileNotFoundError, KeyError) as error:
        json.dump({"error": str(error)}, sys.stdout)


main()
