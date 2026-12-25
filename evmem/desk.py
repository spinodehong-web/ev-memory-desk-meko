"""EV Memory Desk: three diagnostic agents + one human reviewer sharing (or not sharing) memory.

Agent policy is deterministic and identical in both modes, so any difference comes from
whether memory is shared through Meko. No LLM and no paid API is used in the MVP.
"""
import json
import re
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

CODE_IN_TEXT = re.compile(r"Scan tool code: ([A-Z0-9_]+)\.")
STOP = set("the a an and or of to in on at for is are was were be been customer reports owner says please "
           "advise workshop ticket incoming case vehicle waiting bay asks fix with after from not".split())
REUSE_THRESHOLD = 0.30  # Meko memory_search similarity, for tickets without a code
MIN_OVERLAP = 0.30      # share of ticket content words also present in the stored fix record
MIN_SHARED_WORDS = 2    # at least this many content words in common before reusing a fix


def tokens(text):
    """Approximate LLM tokens as characters / 4."""
    return max(1, round(len(text) / 4))


def words(text):
    return {w for w in re.findall(r"[a-z0-9_]+", text.lower()) if w not in STOP and len(w) > 2}


def load_data():
    tickets = json.loads((DATA / "tickets.json").read_text())
    gold = json.loads((DATA / "gold_fixes.json").read_text())
    kb_text = (DATA / "knowledge_base.md").read_text()
    entries = []
    for block in kb_text.split("## Issue ")[1:]:
        code = block.split("\n", 1)[0].strip()
        entries.append({"code": code, "text": "## Issue " + block.strip()})
    return tickets, gold, entries


class Reviewer:
    """Human-in-the-loop: approves candidate fixes before they enter shared memory,
    and resolves escalated novel issues."""

    def __init__(self, memory, gold):
        self.m = memory
        self.gold = gold
        self.approved = 0
        self.rejected = 0
        self.human_resolutions = 0

    def review_candidate(self, code, fix, ticket_id, agent, symptoms=""):
        # Synthetic reviewer: approve only if the candidate matches the reference fix for that code.
        if self.gold["known"].get(code) == fix:
            self.approved += 1
            self.m.add_fix("human-reviewer", code, fix, ticket_id, status="approved", learned_from=agent,
                           symptoms=symptoms)
            return True
        self.rejected += 1
        return False

    def resolve_novel(self, code, ticket_id):
        fix = self.gold["human_fixes"].get(code)
        if not fix:
            return None
        self.human_resolutions += 1
        self.m.add_fix("human-reviewer", code, fix, ticket_id, status="approved", learned_from=getattr(self, "escalating_agent", "human-escalation"),
                                     symptoms=getattr(self, "escalating_text", ""))
        return fix


class DiagAgent:
    def __init__(self, name, memory, reviewer, gold, mode):
        self.name = name
        self.m = memory
        self.reviewer = reviewer
        self.gold = gold
        self.mode = mode  # "meko" or "baseline"

    def _match_private(self, ticket_text, code, hits):
        tw = words(ticket_text)
        best = None
        for h in hits:
            if code and h["code"] == code:
                return h, 1.0
            hw = words(h.get("symptoms", "") + " " + h["text"])
            j = len(tw & hw) / max(1, len(tw | hw))
            if best is None or j > best[1]:
                best = (h, j)
        if best and best[1] >= 0.2:
            return best
        return None, 0.0

    def handle(self, ticket):
        t0 = time.perf_counter()
        text = ticket["text"]
        m = CODE_IN_TEXT.search(text)
        code = m.group(1) if m else None
        steps = ["triage: read ticket"]
        trace = {"ticket_id": ticket["ticket_id"], "agent": self.name, "ticket": text, "code_in_ticket": code}
        context_tokens = 0

        # 1. Search memory before solving.
        hits = self.m.search_fixes(self.name, text)
        steps.append("search memory")
        chosen, score = None, 0.0
        tw = words(text)
        for h in hits:
            if code is not None:
                # Ticket names its code: reuse only a fix stored for the same code.
                if h["code"] == code:
                    chosen, score = h, h["score"]
                    break
                continue
            shared = len(tw & words(h["text"]))
            overlap = shared / max(1, len(tw)) if shared >= MIN_SHARED_WORDS else 0.0
            h["overlap"] = round(overlap, 3)
            if self.mode == "meko":
                ok = (h["score"] or 0) >= REUSE_THRESHOLD and overlap >= MIN_OVERLAP
            else:
                ok = overlap >= MIN_OVERLAP
            if ok and (chosen is None or overlap > score):
                chosen, score = h, overlap
        trace["memory_hits"] = [{"code": h["code"], "score": h["score"], "learned_by": h["learned_by"],
                                 "source_ticket": h["source_ticket"]} for h in hits[:3]]

        if chosen:
            steps.append("reuse known fix")
            answer = chosen["text"].split(" Fix: ", 1)[-1]
            outcome = "reused"
            learned_by = chosen.get("learned_by")
            trace["reused_from"] = {"learned_by": learned_by, "source_ticket": chosen.get("source_ticket"),
                                    "score": score}
        else:
            # 2. Not in memory: search the knowledge base.
            kb, savings = self.m.search_context(self.name, f"Issue {code}. {text}" if code else text)
            steps.append("search knowledge base")
            context_tokens += sum(tokens(k["text"]) for k in kb)
            trace["kb_hits"] = [{"code": k.get("code"), "score": k.get("score")} for k in kb[:3]]
            if savings:
                trace["meko_token_savings"] = savings
            entry = None
            if code:
                entry = next((k for k in kb if k.get("code") == code), None)
                if entry is None and self.mode == "baseline":
                    entry = None
            else:
                tw = words(text)
                best = None
                for k in kb:
                    kw = words(k["text"])
                    j = len(tw & kw) / max(1, len(tw))
                    if best is None or j > best[1]:
                        best = (k, j)
                if best and best[1] >= 0.3:
                    entry = best[0]
            kcode = entry.get("code") if entry else None
            if entry and kcode in self.gold["known"]:
                n = self.gold["steps"][kcode]
                steps += [f"diagnostic check {i+1}" for i in range(n)]
                fix = self.gold["known"][kcode]
                # 3. Candidate fix goes to the human reviewer before it becomes shared memory.
                self.m.add_fix(self.name, kcode, fix, ticket["ticket_id"], status="pending", symptoms=text)
                steps.append("submit candidate fix for human review")
                ok = self.reviewer.review_candidate(kcode, fix, ticket["ticket_id"], self.name, symptoms=text)
                steps.append("reviewer approved fix" if ok else "reviewer rejected fix")
                answer = fix
                outcome = "solved_from_kb"
                code = kcode
            else:
                steps.append("escalate to human technician")
                novel = ticket["code"]
                self.reviewer.escalating_agent = self.name
                self.reviewer.escalating_text = text
                fix = self.reviewer.resolve_novel(novel, ticket["ticket_id"])
                if fix:
                    steps.append("human fix written back to memory")
                    answer = fix
                    outcome = "escalated_human_resolved"
                else:
                    answer = "Escalated to human technician; no resolution recorded yet."
                    outcome = "escalated_open"
                code = novel
        latency = time.perf_counter() - t0
        trace.update({"outcome": outcome, "answer": answer, "steps": steps, "n_steps": len(steps),
                      "context_tokens_est": context_tokens, "latency_ms": round(latency * 1000, 1),
                      "resolved_code": code})
        self.m.record_turn(self.name, text, answer, steps[:4], f"Outcome: {outcome}.",
                           {"ticket_id": ticket["ticket_id"], "outcome": outcome})
        return trace


def run_mode(mode, memory, tickets, gold):
    reviewer = Reviewer(memory, gold)
    agents = {n: DiagAgent(n, memory, reviewer, gold, mode) for n in ["diag-agent-a", "diag-agent-b", "diag-agent-c"]}
    traces = []
    for t in tickets:
        traces.append(agents[t["assigned_agent"]].handle(t))
    return traces, reviewer
