"""Synchronous wrapper around an MCP stdio client session.

The agent loop is synchronous, so the async MCP session lives on a background event loop thread.
"""
from __future__ import annotations

import asyncio
import os
import sys
import threading
from contextlib import AsyncExitStack

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


class MCPToolError(Exception):
    pass


class MCPToolClient:
    def __init__(self, env: dict[str, str]):
        self._env = {**os.environ, **env}
        self._loop = asyncio.new_event_loop()
        self._thread = threading.Thread(target=self._loop.run_forever, daemon=True)
        self._stack: AsyncExitStack | None = None
        self._session: ClientSession | None = None
        self.tool_names: list[str] = []

    # -- lifecycle
    def start(self) -> "MCPToolClient":
        self._thread.start()
        self._run(self._astart())
        return self

    async def _astart(self):
        params = StdioServerParameters(command=sys.executable, args=["-m", "rtl_agent.mcp_server"], env=self._env)
        self._stack = AsyncExitStack()
        read, write = await self._stack.enter_async_context(stdio_client(params))
        self._session = await self._stack.enter_async_context(ClientSession(read, write))
        await self._session.initialize()
        tools = await self._session.list_tools()
        self.tool_names = [t.name for t in tools.tools]

    def close(self):
        if self._stack:
            try:
                self._run(self._stack.aclose(), timeout=10)
            except Exception:
                pass
        self._loop.call_soon_threadsafe(self._loop.stop)

    def __enter__(self):
        return self.start()

    def __exit__(self, *exc):
        self.close()

    # -- calls
    def _run(self, coro, timeout: float = 60):
        return asyncio.run_coroutine_threadsafe(coro, self._loop).result(timeout)

    def call(self, name: str, args: dict, timeout: float = 60) -> str:
        """Call a tool. Returns text, raises MCPToolError on tool-level errors."""
        res = self._run(self._session.call_tool(name, args), timeout=timeout)
        text = "\n".join(getattr(c, "text", "") for c in res.content)
        if res.isError:
            raise MCPToolError(text or f"{name} failed")
        return text
