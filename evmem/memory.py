"""Memory backends.

SharedMekoMemory  - collective memory in one Meko datapack, shared by all agents.
PrivateMemory     - baseline: each agent keeps its own in-process notes (no sharing).
"""
import json
import re

FIX_RE = re.compile(r"FIX\[([A-Z0-9_]+)\]")


class SharedMekoMemory:
    name = "meko_shared"

    def __init__(self, client, datapack_id):
        self.c = client
        self.dp = datapack_id
        self.conv = {}

    def conv_for(self, agent):
        if agent not in self.conv:
            self.conv[agent] = self.c.new_conversation(agent, self.dp, title=f"EV Memory Desk - {agent}")
        return self.conv[agent]

    def upload_kb(self, path):
        cid = self.conv_for("kb-loader")
        return self.c.call("knowledgebase_upload_file", path=str(path), conversation_id=cid, datapack_id=self.dp)

    def search_fixes(self, agent, query):
        """Search approved fixes in collective memory (pending candidates are filtered out)."""
        cid = self.conv_for(agent)
        r = self.c.call("memory_search", query=query, conversation_id=cid, datapack_id=self.dp,
                        agent_id=agent, limit=5, filters=json.dumps({"kind": "fix", "status": "approved"}))
        hits = []
        for m in r.get("results", []):
            mm = FIX_RE.search(m.get("memory", ""))
            hits.append({"id": m["id"], "text": m["memory"], "code": mm.group(1) if mm else None,
                         "score": m.get("score"), "learned_by": (m.get("metadata") or {}).get("learned_from") or m.get("agent_id"),
                         "source_ticket": (m.get("metadata") or {}).get("ticket_id")})
        return hits

    def search_context(self, agent, query):
        """One context_search across memory, knowledge base and past conversations."""
        cid = self.conv_for(agent)
        r = self.c.call("context_search", query=query, conversation_id=cid, datapack_id=self.dp,
                        agent_id=agent, limit=20)
        res = r.get("results", {})
        kb = []
        for k in res.get("knowledge_base", []):
            text = k.get("chunk_text", "")
            m = re.search(r"Issue ([A-Z0-9_]+)", text)
            kb.append({"text": text, "code": m.group(1) if m else None, "score": k.get("rerank_score")})
        return kb, r.get("token_savings")

    def add_fix(self, agent, code, fix, ticket_id, status="approved", learned_from="agent", symptoms=""):
        cid = self.conv_for(agent)
        prefix = "FIX" if status == "approved" else "PENDING"
        r = self.c.call("memory_add", conversation_id=cid, datapack_id=self.dp, agent_id=agent,
                        text=f"{prefix}[{code}] Symptom: {symptoms} Fix: {fix}",
                        metadata=json.dumps({"kind": "fix", "status": status, "code": code,
                                             "ticket_id": ticket_id, "learned_from": learned_from}))
        return r["results"][0]["id"]

    def record_turn(self, agent, ticket_text, answer, plan, reasoning, meta):
        cid = self.conv_for(agent)
        self.c.call("conversation_add_message", conversation_id=cid, datapack_id=self.dp, agent_id=agent,
                    input=ticket_text, output=answer, plan=plan, reasoning=reasoning,
                    metadata=json.dumps(meta))

    def metrics(self):
        cid = self.conv_for("kb-loader")
        return self.c.call("datapack_metrics", conversation_id=cid, datapack_id=self.dp)


class PrivateMemory:
    """Baseline: no shared context. Each agent only remembers what it solved itself."""
    name = "baseline_private"

    def __init__(self, kb_entries):
        self.kb = kb_entries
        self.notes = {}

    def search_fixes(self, agent, query):
        return [dict(f) for f in self.notes.get(agent, [])]

    def search_context(self, agent, query):
        return [dict(e) for e in self.kb], None

    def add_fix(self, agent, code, fix, ticket_id, status="approved", learned_from="agent", symptoms=""):
        if status != "approved":
            return f"pending-{ticket_id}"
        # A human fix is written back only into the notes of the agent that escalated.
        owner = learned_from if learned_from in ("diag-agent-a", "diag-agent-b", "diag-agent-c") else agent
        self.notes.setdefault(owner, []).append({"id": f"{owner}-{ticket_id}", "text": f"FIX[{code}] Symptom: {symptoms} Fix: {fix}",
                                                 "code": code, "score": None, "learned_by": learned_from if learned_from != "agent" else agent,
                                                 "source_ticket": ticket_id, "symptoms": symptoms})
        return f"{agent}-{ticket_id}"

    def record_turn(self, *a, **k):
        pass

    def metrics(self):
        return None
