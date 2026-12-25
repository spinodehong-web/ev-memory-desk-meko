# EV Memory Desk

**Never solve the same EV diagnostic ticket twice.** Three diagnostic support agents share one
[Meko](https://mekodata.ai/) datapack as collective memory, so a fix learned (and reviewed) by one agent is
reused by the others the next time the same symptom appears.

Built for **ContextCon: Remember Everything** (YugabyteDB / HackerEarth), theme
**02 - Agentic support: "Never Solve It Twice"**. The scenario comes from real EV / Tesla-style diagnostic
support work ([spinode.cc/tesla](https://www.spinode.cc/tesla)).

- Live side-by-side demo page: [spinodehong-web.github.io/ev-memory-desk-meko](https://spinodehong-web.github.io/ev-memory-desk-meko/) (source: [results/demo.html](results/demo.html))
- Demo video (4:06, narrated): [spinodehong-web.github.io/ev-memory-desk-meko/video.html](https://spinodehong-web.github.io/ev-memory-desk-meko/video.html)
- Per-ticket decision traces: [results/decision_traces.md](results/decision_traces.md)
- Latest comparison table: [results/results.md](results/results.md)

## The problem

In a diagnostic support desk, the same faults come back again and again: a weak 12 V battery, a stuck
charge-port lock, TPMS warnings after a tire rotation. When every agent works from its own notes, each
agent re-diagnoses a fault that a colleague already solved, and a fix found by a human technician after an
escalation never reaches the other agents.

EV Memory Desk puts one shared, human-reviewed memory between the agents and measures the difference.

## How it works

```mermaid
flowchart LR
    T[Incoming ticket] --> A[diag-agent-a / b / c]
    A -->|1. memory_search<br/>status = approved| M[(Meko datapack<br/>shared memory)]
    M -->|approved fix found| R[Reuse fix<br/>record which agent learned it]
    M -->|no match| K[2. context_search<br/>knowledge base]
    K -->|known issue| P[Solve from KB<br/>store candidate as PENDING]
    P --> H{Human reviewer}
    H -->|approved| M
    K -->|unknown issue| E[3. Escalate to human technician]
    E -->|human resolution written back| M
    A -->|every ticket: plan, reasoning, outcome| C[(Meko conversations<br/>decision trace)]
```

1. **Search before solving.** Each agent calls Meko `memory_search` first, filtered to
   `kind=fix, status=approved`. A ticket that names a scan-tool code only reuses a fix stored for the same
   code; a ticket without a code reuses a fix only if the Meko similarity score and the word overlap with the
   stored symptom both pass a threshold.
2. **Knowledge base.** If memory has no usable fix, the agent calls `context_search`, which searches the
   uploaded synthetic EV knowledge base (`data/knowledge_base.md`, 12 issues) together with memory and past
   conversations, and returns only the relevant chunks.
3. **Human in the loop.** A newly found fix is stored with `memory_add` as `PENDING`. The reviewer approves it,
   and only then is an `APPROVED` copy written to shared memory. Because searches filter on
   `status=approved`, an unreviewed fix is never reused.
4. **Learn from people.** Unknown issues are escalated. When the human technician resolves one, the resolution
   is written back to shared memory, and the next agent that sees the same symptom, whichever agent it is,
   reuses it.
5. **Decision traces.** Every ticket is saved as a Meko conversation turn (`conversation_add_message` with the
   plan, reasoning and outcome). `results/decision_traces.md` explains each decision in plain language,
   including which agent first learned a reused fix and on which ticket.

**Baseline.** The identical agent policy runs with `PrivateMemory`: each agent keeps only its own notes, and a
human fix is written back only to the notes of the agent that escalated. Any difference between the two modes
therefore comes from sharing memory through Meko.

**No LLM and no paid API.** The agent policy is deterministic, and Meko runs locally (open source, Apache-2.0)
with local embedding models. The code uses only the Python standard library.

## Results: three consecutive runs

37 synthetic tickets handled in order by 3 agents (`diag-agent-a`, `diag-agent-b`, `diag-agent-c`):
12 first-time issues, 20 repeats, 3 novel issues, and 2 repeats of an issue first resolved by a human.
"Repeat tickets" = the 22 tickets whose issue had already been solved earlier in the queue.

| Run | Mode | Repeat tickets: avg steps | Repeat tickets: avg context tokens (est.) | Reused fixes | Cross-agent reuse | Accuracy |
|---|---|---|---|---|---|---|
| 1 | Baseline, private notes | 8.14 | 709.1 | 6 | 0 | 100% |
| 1 | Meko shared memory | 5.09 | 27.6 | 16 | 11 | 100% |
| 2 | Baseline, private notes | 8.14 | 709.1 | 6 | 0 | 100% |
| 2 | Meko shared memory | 5.64 | 37.1 | 14 | 10 | 100% |
| 3 | Baseline, private notes | 8.14 | 709.1 | 6 | 0 | 100% |
| 3 | Meko shared memory | 5.45 | 32.0 | 15 | 10 | 100% |

Summary across the three runs:

- **Steps on repeat tickets:** 8.14 -> 5.09-5.64 (about 31-37% fewer).
- **Context read on repeat tickets:** about 709 -> 28-37 estimated tokens (about 95% less), because the
  baseline reads the whole knowledge base while Meko returns the matching approved fix.
- **Cross-agent reuse:** 0 -> 10-11 fixes reused by an agent that did not learn them.
- **Accuracy:** 100% in both modes in every run, so the savings do not come at the cost of wrong answers.

Notes on the numbers:

- Context tokens are estimated as (characters of context the agent read) / 4. They are not billed LLM tokens.
- Meko's own `datapack_metrics` reported a context-efficiency saving of 62-67% for the datapack in these runs.
- Meko reuse varies between 14 and 16 across runs because semantic search ranking varies slightly.
  The raw output of each run is in [`results/runs/`](results/runs).
- The files in `results/` (and the demo page) are the output of run 3.
- All tickets, fixes and knowledge-base entries are synthetic demo content written for this prototype.
  They are illustrative workflows, not manufacturer service procedures.

## Meko integration

The prototype talks to a local Meko server over MCP (Streamable HTTP, `http://127.0.0.1:7777/mcp`) with a
small standard-library client in [`evmem/meko_client.py`](evmem/meko_client.py).

| Meko tool | Used for |
|---|---|
| `conversation_create` | One conversation per agent (and one for the knowledge-base loader), attached to the datapack |
| `datapack_create` | Creates the shared datapack that all agents use |
| `knowledgebase_upload_file` | Uploads `data/knowledge_base.md` |
| `memory_search` | Looks up approved fixes before solving (metadata filter `kind=fix, status=approved`) |
| `context_search` | Searches memory, knowledge base and conversations when memory has no fix |
| `memory_add` | Stores pending candidates, approved fixes and human resolutions, with metadata (`status`, `code`, `ticket_id`, `learned_from`) |
| `conversation_add_message` | Records each ticket as a decision trace (plan, reasoning, outcome) |
| `datapack_metrics` | Reports Meko's context-efficiency and relevance metrics |

The local Meko access token is read at runtime from `~/.meko/client.token` (or the `MEKO_TOKEN` environment
variable). It is never printed and is not stored in this repository.

## Setup

Requirements: Python 3.9+ and Meko (Linux x64/arm64 or Apple Silicon macOS 14+).

```bash
curl -fsSL https://mekodata.ai/install.sh | sh -s -- --no-service --non-interactive
export PATH="$HOME/.local/bin:$PATH"
meko start
meko status        # should report the context engine as ready
```

## Run

```bash
python3 data/make_dataset.py          # regenerate the 37 synthetic tickets (fixed seed)
python3 run_demo.py                   # baseline + Meko shared memory; writes results/
python3 run_demo.py --baseline-only   # baseline only, Meko not needed
python3 -m unittest -v tests/test_mvp.py
```

Outputs in `results/`:

| File | Content |
|---|---|
| `results.md` | Comparison table and Meko datapack metrics |
| `results.json` | Summary plus every decision trace |
| `decision_traces.md` | Plain-language decision trace for each ticket |
| `demo.html` | Side-by-side view of both modes; open it in a browser |
| `runs/run_1.json` ... `run_3.json` | The three measured runs reported above |

The tests check that the ticket set meets the challenge size (30+ tickets with repeats), that private notes
never leak between agents in the baseline, and that shared memory produces cross-agent reuse with correct
answers while unresolved novel issues stay escalated.

## Repository layout

```
evmem/meko_client.py   Minimal MCP client for local Meko
evmem/memory.py        SharedMekoMemory (Meko datapack) and PrivateMemory (baseline)
evmem/desk.py          Diagnostic agents, human reviewer, ticket loop
data/                  Synthetic tickets, reference fixes, knowledge base, dataset generator
run_demo.py            Runs both modes and writes the reports
tests/test_mvp.py      Unit and integration tests
results/               Measured outputs
```

## License

MIT
