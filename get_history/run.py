#!/usr/bin/env -S uv run
# /// script
# dependencies = ["requests"]
# ///

import datetime
import json
import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import ha_client


def main() -> None:
    """Get state history for a Home Assistant entity over a time period."""
    params = json.load(sys.stdin)

    try:
        entity_id = params["entity_id"]
        start = params.get("start")
        end = params.get("end")

        if start is None:
            start = (
                datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=1)
            ).isoformat()

        query_params: dict[str, str] = {"filter_entity_id": entity_id}
        if end is not None:
            query_params["end_time"] = end

        response = ha_client.request(
            "GET", f"/api/history/period/{start}", params=query_params
        )
        response_json = response.json()

        history = response_json[0] if response_json else []
        json.dump({"history": history}, sys.stdout)
    except (requests.HTTPError, FileNotFoundError, KeyError) as error:
        json.dump({"error": str(error)}, sys.stdout)


main()
