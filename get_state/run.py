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
    """Get the current state and attributes of one or more Home Assistant entities."""
    params = json.load(sys.stdin)

    try:
        entity_ids = [e.strip() for e in params["entity_id"].split(",")]
        states = []

        for entity_id in entity_ids:
            try:
                response = ha_client.request("GET", f"/api/states/{entity_id}")
                states.append(response.json())
            except requests.HTTPError as error:
                if error.response is not None and error.response.status_code == 404:
                    states.append({"entity_id": entity_id, "error": "not found"})
                else:
                    raise

        json.dump({"states": states}, sys.stdout)
    except (requests.HTTPError, FileNotFoundError, KeyError) as error:
        json.dump({"error": str(error)}, sys.stdout)


main()
