# EV Memory Desk - results

Synthetic ticket set. Context tokens are estimated as characters/4 of the context each agent read.

| Mode | Slice | Tickets | Avg steps | Avg context tokens (est.) | Avg latency ms | Accuracy |
|---|---|---|---|---|---|---|
| baseline_private | all | 37 | 8.57 | 816.9 | 0.1 | 1.0 |
| baseline_private | first_time | 15 | 9.2 | 975 | 0.0 | 1.0 |
| baseline_private | repeat | 22 | 8.14 | 709.1 | 0.1 | 1.0 |
| meko_shared | all | 37 | 7.14 | 69.4 | 95.4 | 1.0 |
| meko_shared | first_time | 15 | 9.2 | 116.3 | 146.8 | 1.0 |
| meko_shared | repeat | 22 | 5.73 | 37.3 | 60.3 | 1.0 |

| Mode | Reused fixes | Cross-agent reuse |
|---|---|---|
| baseline_private | 6 | 0 |
| meko_shared | 14 | 10 |

## Meko datapack

```json
{
  "datapack_name": "ev-memory-desk-569cea",
  "datapack_id": "ffd6cbea-9c3a-4337-b02f-f3cf0a71ff91",
  "mcp_calls": 150,
  "reviewer": {
    "approved": 20,
    "rejected": 0,
    "human_resolutions": 2
  },
  "metrics": {
    "context_efficiency": {
      "saved_pct": 64,
      "tokens_saved": 200000,
      "tokens_sent": 112000
    },
    "context_relevance": {
      "high": 3,
      "low": 341,
      "mid": 34,
      "relevant_pct": 10
    },
    "context_size": {
      "tokens": 23108,
      "knowledge": {
        "count": 13,
        "tokens": 13000
      },
      "memories": {
        "count": 42,
        "tokens": 8400
      },
      "conversations": {
        "count": 37,
        "tokens": 1708
      }
    },
    "datapack_id": "ffd6cbea-9c3a-4337-b02f-f3cf0a71ff91",
    "datapack_name": "ev-memory-desk-569cea",
    "days": 90,
    "searches": 24,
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
