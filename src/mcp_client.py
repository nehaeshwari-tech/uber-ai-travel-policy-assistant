import asyncio
import json
import os
import sys

from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


BASE_DIR = Path(__file__).resolve().parent.parent
SERVER_PATH = BASE_DIR / "mcp" / "server.py"


async def _call_tool(tool_name, arguments):
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_PATH)],
        env={"PYTHONPATH": str(BASE_DIR)}
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            result = await session.call_tool(
                tool_name,
                arguments
            )

            if result.isError:
                raise RuntimeError(result.content[0].text)

            return json.loads(result.content[0].text)


def call_mcp_tool(tool_name, arguments):
    return asyncio.run(_call_tool(tool_name, arguments))