"""Initialize the installed server, exercise discovery and demo, and verify live budget enforcement."""

import asyncio
import os
import shutil

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    command = shutil.which("social2api-mcp")
    assert command
    params = StdioServerParameters(command=command, env={**os.environ, "SOCIAL2API_MAX_ATTEMPTS": "0"})
    async with stdio_client(params) as (read, write), ClientSession(read, write) as session:
        await session.initialize()
        tools = {tool.name for tool in (await session.list_tools()).tools}
        assert tools == {"social_catalog", "social_describe", "social_prices", "social_demo", "social_live"}
        found = await session.call_tool("social_catalog", {"query": "douyin", "limit": 2})
        assert not found.isError and len(found.structuredContent["capabilities"]) == 2
        sample = await session.call_tool("social_demo", {"task": "rednote", "params": {"query": "城市骑行", "limit": 2}})
        assert not sample.isError and sample.structuredContent["requestCount"] == 0 and len(sample.structuredContent["rows"]) == 2
        blocked = await session.call_tool("social_live", {"task": "rednote", "params": {"query": "城市骑行"}, "max_requests": 1, "confirm_live": True})
        assert blocked.isError
        print("stdio initialized, five tools exposed, anonymous catalog and demo returned, live cap enforced")


if __name__ == "__main__":
    asyncio.run(main())
