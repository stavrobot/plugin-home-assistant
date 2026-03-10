import json
from pathlib import Path

import requests


def get_client() -> tuple[str, dict]:
    """Read config.json from the plugin root and return the base URL and auth headers.

    The config.json lives one level above each tool's working directory, but this
    module itself lives at the plugin root. We resolve the config path relative to
    this file so it works regardless of the caller's working directory.
    """
    config_path = Path(__file__).resolve().parent / "config.json"
    config = json.loads(config_path.read_text())
    base_url = config["url"].rstrip("/")
    headers = {
        "Authorization": f"Bearer {config['access_token']}",
        "Content-Type": "application/json",
    }
    return base_url, headers


def request(method: str, path: str, **kwargs) -> requests.Response:
    """Make an authenticated request to the Home Assistant REST API.

    Raises requests.HTTPError on non-2xx responses so callers can handle errors
    without needing to check status codes themselves.
    """
    base_url, headers = get_client()
    response = requests.request(
        method,
        f"{base_url}{path}",
        headers=headers,
        **kwargs,
    )
    response.raise_for_status()
    return response
