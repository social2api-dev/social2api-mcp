"""Local stdio MCP for Social2API. Only explicitly budgeted tools can call live data."""

import os
from typing import Literal

from mcp.server.fastmcp import FastMCP

from social2api_mcp_client import Social2API

server = FastMCP("Social2API")
client = Social2API()
Task = Literal["rednote", "douyin", "channels"]


@server.tool(structured_output=True)
def social_catalog(query: str = "", limit: int = 10) -> dict[str, object]:
    """Read and filter Social2API's public catalog. This call never consumes credits."""
    catalog = client.catalog()
    if not 1 <= limit <= 50:
        raise ValueError("limit must be between 1 and 50")
    records = catalog.get("operations", [])
    needle = query.casefold().strip()
    matched = [item for item in records if needle in " ".join(
        str(item.get(field, "")) for field in ("id", "path", "platform", "description")
    ).casefold()]
    return {"count": len(matched), "capabilities": matched[:limit], "prices": "https://social2api.com/prices.json"}


@server.tool(structured_output=True)
def social_describe(capability: str) -> dict[str, object]:
    """Read public parameter and pricing metadata for one catalog capability."""
    return client.describe(capability)


@server.tool(structured_output=True)
def social_prices() -> dict[str, object]:
    """Read public prices, billing requirements and top-up availability."""
    return client.prices()


@server.tool(structured_output=True)
def social_demo(task: Task, params: dict) -> dict[str, object]:
    """Run a free synthetic task for schema testing. This returns sample data and zero upstream attempts."""
    return client.run(task, params)


@server.tool(structured_output=True)
def social_live(task: Task, params: dict, max_requests: int, confirm_live: bool = False) -> dict[str, object]:
    """Fetch real data with a scoped key. Each attempt can consume prepaid credits."""
    configured = os.getenv("SOCIAL2API_MAX_ATTEMPTS", "0")
    if not configured.isascii() or not configured.isdecimal() or len(configured) > 2:
        raise ValueError("Configure SOCIAL2API_MAX_ATTEMPTS between 0 and 36")
    cap = int(configured)
    if not confirm_live or not 1 <= max_requests <= cap <= 36:
        raise ValueError("Confirm live data and choose a budget within SOCIAL2API_MAX_ATTEMPTS")
    return client.run(task, params, mode="live", max_requests=max_requests)


def main():
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
