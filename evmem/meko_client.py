"""Minimal MCP (Streamable HTTP) client for a local Meko server. Standard library only.

The local Meko token is read from ~/.meko/client.token (or $MEKO_TOKEN) and is never printed.
"""
import json
import os
import pathlib
import urllib.request


class MekoError(RuntimeError):
    pass


def _token():
    tok = os.environ.get("MEKO_TOKEN")
    if tok:
        return tok.strip()
    p = pathlib.Path.home() / ".meko" / "client.token"
    if not p.exists():
        raise MekoError("Local Meko token not found. Start Meko with 'meko start' first.")
    return p.read_text().strip()


class MekoClient:
    def __init__(self, url=None):
        self.url = url or os.environ.get("MEKO_MCP_URL", "http://127.0.0.1:7777/mcp")
        self.token = _token()
        self.session = None
        self._id = 0
        self.calls = 0
        self._rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                                 "clientInfo": {"name": "ev-memory-desk", "version": "0.1"}})
        self._rpc("notifications/initialized", notify=True)

    def _rpc(self, method, params=None, notify=False):
        self._id += 1
        body = {"jsonrpc": "2.0", "method": method}
        if not notify:
            body["id"] = self._id
        if params is not None:
            body["params"] = params
        req = urllib.request.Request(self.url, data=json.dumps(body).encode(), method="POST")
        req.add_header("Content-Type", "application/json")
        req.add_header("Accept", "application/json, text/event-stream")
        req.add_header("Authorization", "Bearer " + self.token)
        if self.session:
            req.add_header("Mcp-Session-Id", self.session)
        with urllib.request.urlopen(req, timeout=120) as r:
            if r.headers.get("Mcp-Session-Id"):
                self.session = r.headers.get("Mcp-Session-Id")
            raw = r.read().decode()
        if not raw.strip():
            return None
        if raw.lstrip().startswith("{"):
            return json.loads(raw)
        for line in raw.splitlines():
            if line.startswith("data:"):
                return json.loads(line[5:].strip())
        raise MekoError("Unexpected MCP response")

    def call(self, tool, **args):
        self.calls += 1
        r = self._rpc("tools/call", {"name": tool, "arguments": args})
        if "error" in r:
            raise MekoError(f"{tool}: {r['error']}")
        res = r["result"]
        text = res["content"][0]["text"] if res.get("content") else "{}"
        try:
            out = json.loads(text)
        except json.JSONDecodeError:
            out = {"text": text}
        if isinstance(out, dict) and out.get("error"):
            raise MekoError(f"{tool}: {out}")
        return out

    def new_conversation(self, agent_id, datapack_id=None, title=None):
        args = {"agent_id": agent_id}
        if datapack_id:
            args["datapack_id"] = datapack_id
        if title:
            args["title"] = title
        return self.call("conversation_create", **args)["id"]

    def create_datapack(self, name, conversation_id):
        return self.call("datapack_create", name=name, conversation_id=conversation_id)["datapack_id"]
