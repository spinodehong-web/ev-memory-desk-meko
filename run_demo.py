#!/usr/bin/env python3
"""Run the EV Memory Desk on the synthetic ticket set, with and without shared Meko memory.

Usage:
  python3 run_demo.py            # baseline + Meko, writes results/
  python3 run_demo.py --baseline-only
"""
import argparse
import html
import json
import statistics
import sys
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from evmem.desk import load_data, run_mode  # noqa: E402
from evmem.memory import PrivateMemory, SharedMekoMemory  # noqa: E402

RESULTS = ROOT / "results"
FENCE = chr(96) * 3


def expected_answer(ticket, gold):
    c = ticket["code"]
    if c in gold["known"]:
        return gold["known"][c]
    return gold["human_fixes"].get(c)  # None => should stay escalated


def summarize(traces, tickets, gold):
    by_id = {t["ticket_id"]: t for t in tickets}
    rows = []
    for tr in traces:
        exp = expected_answer(by_id[tr["ticket_id"]], gold)
        correct = (tr["answer"] == exp) if exp else tr["outcome"] == "escalated_open"
        rows.append({**tr, "kind": by_id[tr["ticket_id"]]["kind"], "correct": correct})

    def agg(sel):
        xs = [r for r in rows if sel(r)]
        if not xs:
            return {"n": 0}
        return {"n": len(xs),
                "avg_steps": round(statistics.mean(r["n_steps"] for r in xs), 2),
                "avg_context_tokens_est": round(statistics.mean(r["context_tokens_est"] for r in xs), 1),
                "avg_latency_ms": round(statistics.mean(r["latency_ms"] for r in xs), 1),
                "accuracy": round(sum(r["correct"] for r in xs) / len(xs), 3)}

    repeat_kinds = ("repeat", "repeat_after_human")
    return {
        "all": agg(lambda r: True),
        "first_time": agg(lambda r: r["kind"] in ("first", "novel")),
        "repeat": agg(lambda r: r["kind"] in repeat_kinds),
        "reused_count": sum(r["outcome"] == "reused" for r in rows),
        "cross_agent_reuse": sum(r["outcome"] == "reused" and r.get("reused_from", {}).get("learned_by") not in (None, r["agent"]) for r in rows),
        "rows": rows,
    }


def write_reports(summary, datapack_info):
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "results.json").write_text(json.dumps({"summary": {k: {kk: vv for kk, vv in v.items() if kk != "rows"}
                                                                  for k, v in summary.items()},
                                                      "datapack": datapack_info,
                                                      "traces": {k: v["rows"] for k, v in summary.items()}},
                                                     indent=2, ensure_ascii=False))
    lines = ["# EV Memory Desk - results", "",
             "Synthetic ticket set. Context tokens are estimated as characters/4 of the context each agent read.", "",
             "| Mode | Slice | Tickets | Avg steps | Avg context tokens (est.) | Avg latency ms | Accuracy |",
             "|---|---|---|---|---|---|---|"]
    for mode, s in summary.items():
        for sl in ("all", "first_time", "repeat"):
            a = s[sl]
            lines.append(f"| {mode} | {sl} | {a['n']} | {a.get('avg_steps','-')} | {a.get('avg_context_tokens_est','-')} | {a.get('avg_latency_ms','-')} | {a.get('accuracy','-')} |")
    lines += ["", "| Mode | Reused fixes | Cross-agent reuse |", "|---|---|---|"]
    for mode, s in summary.items():
        lines.append(f"| {mode} | {s['reused_count']} | {s['cross_agent_reuse']} |")
    if datapack_info:
        lines += ["", "## Meko datapack", "", FENCE + "json", json.dumps(datapack_info, indent=2)[:3000], FENCE]
    (RESULTS / "results.md").write_text("\n".join(lines) + "\n")

    if "meko_shared" in summary:
        tl = ["# Decision traces (Meko shared-memory run)", ""]
        for r in summary["meko_shared"]["rows"]:
            tl += [f"## {r['ticket_id']} - {r['agent']} - {r['outcome']}", "",
                   f"- Ticket: {r['ticket']}", f"- Steps: {' -> '.join(r['steps'])}",
                   f"- Answer: {r['answer']}"]
            if r.get("reused_from"):
                rf = r["reused_from"]
                tl.append(f"- Reused fix learned by **{rf['learned_by']}** on ticket {rf['source_ticket']} (similarity {rf['score']})")
            if r.get("memory_hits"):
                tl.append("- Memory hits: " + "; ".join(f"{h['code']} ({h['score'] if h['score'] is None else round(h['score'], 3)}, by {h['learned_by']})" for h in r["memory_hits"]))
            tl.append("")
        (RESULTS / "decision_traces.md").write_text("\n".join(tl))
    write_html(summary)


def write_html(summary):
    def table(mode):
        s = summary.get(mode)
        if not s:
            return ""
        trs = []
        for r in s["rows"]:
            rf = r.get("reused_from") or {}
            src = f"{rf.get('learned_by')} / {rf.get('source_ticket')}" if rf else ""
            trs.append("<tr class='" + html.escape(r["outcome"]) + "'><td>" + r["ticket_id"] + "</td><td>" + r["agent"]
                       + "</td><td>" + r["kind"] + "</td><td>" + r["outcome"] + "</td><td>" + str(r["n_steps"])
                       + "</td><td>" + str(r["context_tokens_est"]) + "</td><td>" + html.escape(src) + "</td><td>"
                       + ("yes" if r["correct"] else "no") + "</td></tr>")
        return ("<table><tr><th>Ticket</th><th>Agent</th><th>Kind</th><th>Outcome</th><th>Steps</th>"
                "<th>Context tokens (est.)</th><th>Fix learned by / ticket</th><th>Correct</th></tr>" + "".join(trs) + "</table>")

    cards = []
    for mode, s in summary.items():
        cards.append("<div class='card'><h3>" + mode + "</h3><p>Repeat tickets: avg steps <b>" + str(s["repeat"].get("avg_steps"))
                     + "</b>, avg context tokens <b>" + str(s["repeat"].get("avg_context_tokens_est")) + "</b></p>"
                     + "<p>Reused fixes: <b>" + str(s["reused_count"]) + "</b> (cross-agent: <b>" + str(s["cross_agent_reuse"])
                     + "</b>), accuracy <b>" + str(s["all"].get("accuracy")) + "</b></p></div>")
    page = """<!doctype html><html><head><meta charset='utf-8'><title>EV Memory Desk</title>
<style>body{font-family:system-ui;margin:24px;background:#0f1115;color:#e6e6e6}
.cards{display:flex;gap:16px;flex-wrap:wrap}.card{background:#1a1d24;padding:12px 18px;border-radius:10px}
table{border-collapse:collapse;width:100%;margin:12px 0 28px;font-size:14px}td,th{border-bottom:1px solid #333;padding:4px 8px;text-align:left}
tr.reused td{background:#12351f}tr.escalated_open td,tr.escalated_human_resolved td{background:#3a2a12}</style></head><body>
<h1>EV Memory Desk - shared diagnostic memory on Meko</h1>
<p>Three diagnostic agents (A, B, C) plus a human reviewer. Synthetic EV service tickets. Prototype for ContextCon, theme "Never Solve It Twice".</p>
<div class='cards'>""" + "".join(cards) + "</div><h2>With Meko shared memory</h2>" + table("meko_shared") + "<h2>Baseline: private notes per agent</h2>" + table("baseline_private") + "</body></html>"
    (RESULTS / "demo.html").write_text(page)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline-only", action="store_true")
    args = ap.parse_args()
    tickets, gold, kb_entries = load_data()
    summary = {}

    base_mem = PrivateMemory(kb_entries)
    traces, _ = run_mode("baseline", base_mem, tickets, gold)
    summary["baseline_private"] = summarize(traces, tickets, gold)

    datapack_info = None
    if not args.baseline_only:
        from evmem.meko_client import MekoClient
        client = MekoClient()
        boot = client.new_conversation("kb-loader", title="EV Memory Desk bootstrap")
        dp_name = "ev-memory-desk-" + uuid.uuid4().hex[:6]
        dp = client.create_datapack(dp_name, boot)
        mem = SharedMekoMemory(client, dp)
        up = mem.upload_kb(ROOT / "data" / "knowledge_base.md")
        key = up.get("document_key")
        cid = mem.conv_for("kb-loader")
        kb_status = None
        for _ in range(90):  # poll until every knowledge-base issue is searchable
            kb_hits, _ = mem.search_context("kb-loader", "Issue diagnostic steps recommended fix symptoms")
            found = {k.get("code") for k in kb_hits}
            if set(gold["known"]).issubset(found):
                break
            time.sleep(1)
        kb_status = {"searchable_issues": sorted(c for c in found if c), "expected": len(gold["known"])}
        traces, reviewer = run_mode("meko", mem, tickets, gold)
        summary["meko_shared"] = summarize(traces, tickets, gold)
        try:
            metrics = mem.metrics()
        except Exception as e:
            metrics = {"error": str(e)}
        datapack_info = {"datapack_name": dp_name, "datapack_id": dp, "mcp_calls": client.calls,
                         "reviewer": {"approved": reviewer.approved, "rejected": reviewer.rejected,
                                      "human_resolutions": reviewer.human_resolutions},
                         "metrics": metrics,
                         "kb_status": kb_status}

    write_reports(summary, datapack_info)
    print((RESULTS / "results.md").read_text())


if __name__ == "__main__":
    main()
