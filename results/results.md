# EV Memory Desk - results

Synthetic ticket set. Context tokens are estimated as characters/4 of the context each agent read.

| Mode | Slice | Tickets | Avg steps | Avg context tokens (est.) | Avg latency ms | Accuracy |
|---|---|---|---|---|---|---|
| baseline_private | all | 37 | 8.57 | 816.9 | 0.1 | 1.0 |
| baseline_private | first_time | 15 | 9.2 | 975 | 0.0 | 1.0 |
| baseline_private | repeat | 22 | 8.14 | 709.1 | 0.1 | 1.0 |
| meko_shared | all | 37 | 6.97 | 66.2 | 98.1 | 1.0 |
| meko_shared | first_time | 15 | 9.2 | 116.3 | 150.6 | 1.0 |
| meko_shared | repeat | 22 | 5.45 | 32 | 62.3 | 1.0 |

| Mode | Reused fixes | Cross-agent reuse |
|---|---|---|
| baseline_private | 6 | 0 |
| meko_shared | 15 | 10 |

## Meko datapack

```json
{
  "datapack_name": "ev-memory-desk-00734e",
  "datapack_id": "bbad37d1-989b-4b54-aa9a-b22dd14fc51d",
  "mcp_calls": 147,
  "reviewer": {
    "approved": 19,
    "rejected": 0,
    "human_resolutions": 2
  },
  "metrics": {
    "context_efficiency": {
      "saved_pct": 67,
      "tokens_saved": 200800,
      "tokens_sent": 98200
    },
    "context_relevance": {
      "high": 4,
      "low": 284,
      "mid": 25,
      "relevant_pct": 9
    },
    "context_size": {
      "tokens": 22708,
      "knowledge": {
        "count": 13,
        "tokens": 13000
      },
      "memories": {
        "count": 40,
        "tokens": 8000
      },
      "conversations": {
        "count": 37,
        "tokens": 1708
      }
    },
    "datapack_id": "bbad37d1-989b-4b54-aa9a-b22dd14fc51d",
    "datapack_name": "ev-memory-desk-00734e",
    "days": 90,
    "searches": 23,
    "used_default": false
  },
  "kb_status": {
    "searchable_issues": [
      "BMS_CELL_DRIFT",
      "BRAKE_REGEN_LIM",
      "CAMERA_BLOCKED",
      "CHG_PORT_LOCK",
      "HVAC_NO_HEAT",
      "KEY_NOT_DETECTED",
      "OTA_FAIL",
      "P0A1A",
      "P0A80",
      "P0AA6",
      "TPMS_LOST",
      "U0100"
    ],
    "expected": 12
  }
}
```
