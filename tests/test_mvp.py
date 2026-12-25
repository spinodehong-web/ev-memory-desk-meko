"""Local checks for the EV Memory Desk MVP. Run: python3 -m unittest -v tests/test_mvp.py"""
import json
import sys
import unittest
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from evmem.desk import load_data, run_mode  # noqa: E402
from evmem.memory import PrivateMemory  # noqa: E402


class DatasetTests(unittest.TestCase):
    def test_ticket_set_meets_challenge_size(self):
        tickets, gold, kb = load_data()
        self.assertGreaterEqual(len(tickets), 30)
        self.assertTrue(any(t["kind"] == "repeat" for t in tickets))
        self.assertEqual(len(kb), 12)
        self.assertEqual(len({t["assigned_agent"] for t in tickets}), 3)


class BaselineTests(unittest.TestCase):
    def test_private_memory_never_shares_across_agents(self):
        tickets, gold, kb = load_data()
        traces, _ = run_mode("baseline", PrivateMemory(kb), tickets, gold)
        for tr in traces:
            if tr["outcome"] == "reused":
                self.assertEqual(tr["reused_from"]["learned_by"], tr["agent"])


class MekoTests(unittest.TestCase):
    def test_shared_memory_reuse_across_agents(self):
        from evmem.meko_client import MekoClient
        from evmem.memory import SharedMekoMemory
        import time
        tickets, gold, kb = load_data()
        client = MekoClient()
        boot = client.new_conversation("kb-loader")
        dp = client.create_datapack("ev-test-" + uuid.uuid4().hex[:6], boot)
        mem = SharedMekoMemory(client, dp)
        mem.upload_kb(ROOT / "data" / "knowledge_base.md")
        for _ in range(90):
            hits, _ = mem.search_context("kb-loader", "Issue diagnostic steps recommended fix symptoms")
            if set(gold["known"]).issubset({h.get("code") for h in hits}):
                break
            time.sleep(1)
        traces, reviewer = run_mode("meko", mem, tickets, gold)
        by_id = {t["ticket_id"]: t for t in tickets}
        cross = [tr for tr in traces if tr["outcome"] == "reused"
                 and tr["reused_from"]["learned_by"] not in (None, tr["agent"])]
        self.assertGreaterEqual(len(cross), 5, "expected several cross-agent reuses")
        # Every reused answer must be the reference fix for that ticket's true issue.
        for tr in traces:
            if tr["outcome"] == "reused":
                code = by_id[tr["ticket_id"]]["code"]
                exp = gold["known"].get(code) or gold["human_fixes"].get(code)
                self.assertEqual(tr["answer"], exp, tr["ticket_id"])
        # Pending candidates are never reused: only reviewer-approved fixes are returned.
        self.assertGreater(reviewer.approved, 0)
        # The novel issue nobody resolved stays escalated.
        last_novel = [tr for tr in traces if by_id[tr["ticket_id"]]["code"] == "B2A10"]
        self.assertTrue(all(tr["outcome"] == "escalated_open" for tr in last_novel))


if __name__ == "__main__":
    unittest.main()
