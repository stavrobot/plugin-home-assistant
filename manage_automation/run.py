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
    """Perform CRUD operations on Home Assistant automation configurations."""
    params = json.load(sys.stdin)

    try:
        action = params["action"]
        automation_id = params["automation_id"]

        if action == "get":
            response = ha_client.request("GET", f"/api/config/automation/config/{automation_id}")
            json.dump({"config": response.json()}, sys.stdout)
        elif action == "save":
            config_raw = params.get("config")
            try:
                config = json.loads(config_raw)
            except (json.JSONDecodeError, TypeError) as error:
                json.dump({"error": f"Invalid JSON in 'config' parameter: {error}"}, sys.stdout)
                return
            ha_client.request("POST", f"/api/config/automation/config/{automation_id}", json=config)
            json.dump({"result": "saved", "automation_id": automation_id}, sys.stdout)
        elif action == "delete":
            ha_client.request("DELETE", f"/api/config/automation/config/{automation_id}")
            json.dump({"result": "deleted", "automation_id": automation_id}, sys.stdout)
        else:
            json.dump({"error": f"Unknown action '{action}'. Must be get, save, or delete."}, sys.stdout)
    except (requests.HTTPError, FileNotFoundError, KeyError) as error:
        json.dump({"error": str(error)}, sys.stdout)


main()
