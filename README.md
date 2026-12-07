# Home Assistant plugin for Stavrobot

This plugin lets Stavrobot control and query your Home Assistant instance via the HA REST API. You can turn devices on and off, read the current state of any entity, trigger services and automations, and retrieve historical state data — all through natural-language requests to the assistant.

## Installation

Tell Stavrobot to install the plugin from:

```
https://github.com/stavrobot/plugin-home-assistant
```

## Configuration

After installation, configure the following values:

| Key | Description |
|---|---|
| `url` | The base URL of your Home Assistant instance, e.g. `http://homeassistant.local:8123` |
| `access_token` | A long-lived access token used to authenticate API requests |

To create a long-lived access token: open your Home Assistant profile page (click your username in the sidebar), scroll to the **Long-lived access tokens** section at the bottom, and click **Create token**. Give it a name (e.g. `stavrobot`) and copy the token value — it is only shown once.

## Approvals

On a Stavrobot version that supports tool approvals, `call_service` needs your approval for each service domain (`light`, `switch`, `climate` and so on), and `manage_automation` needs your approval for every call. When the agent makes a call that has no approval, the call does not run and Stavrobot sends you an approval request. You can approve that one call, or allow later calls: any `call_service` call on that domain, or any `manage_automation` call, for 1 hour, for 1 day, or always. You can see and revoke approvals on the `/approvals` page of the web interface.

An approval for `call_service` covers one exact `domain` value, so `light` and `switch` need separate approvals. The approval is per domain, not per entity: it covers every entity that a service in that domain can act on.

`manage_automation` needs approval for every call because an automation you save can call any service later, and that does not go through the approval of `call_service`.

`list_entities`, `get_state` and `get_history` only read and need no approval.

Older Stavrobot versions ignore this setting and call services and manage automations without asking.
