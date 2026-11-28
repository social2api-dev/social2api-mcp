# Social2API Local MCP

A Python 3.10+ stdio server for MCP-aware clients. It can list public endpoint and pricing metadata, run a free synthetic demo, and collect real data on an explicitly configured request budget.

```sh
pipx install https://github.com/social2api-dev/social2api-mcp/releases/download/v0.1.0/social2api_local_mcp-0.1.0-py3-none-any.whl
```

Add the local command `social2api-mcp` to your MCP client and choose stdio. For clients that accept JSON MCP configuration

```json
{"mcpServers": {"social2api": {"command": "social2api-mcp", "env": {"SOCIAL2API_MAX_ATTEMPTS": "0"}}}}
```

- `social_catalog`, `social_describe`, and `social_prices` read public metadata without credentials.
- `social_demo` accepts a hosted task and parameters and returns synthetic data with zero upstream attempts.
- `social_live` requires a scoped key in the inherited environment as `SOCIAL2API_API_KEY`, an operator-set cap in `SOCIAL2API_MAX_ATTEMPTS`, and `confirm_live: true` with a per-call cap at or below the operator cap. Account, key, and wallet limits still apply.

[API documentation](https://social2api.com/docs/) · [SDKs and weekly CLI](https://github.com/social2api-dev/social2api)
