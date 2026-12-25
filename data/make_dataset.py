"""Generate the synthetic EV diagnostic ticket set and knowledge base.

Everything here is SYNTHETIC demo content written for the hackathon prototype.
Fix texts are illustrative workflows, not manufacturer service procedures.
Deterministic (fixed seed) so every run uses the same tickets.
"""
import json, random
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent

ISSUES = {
    "P0A1A": (["generator control module warning after cold start", "power reduced message, code P0A1A stored"],
              "Check 12V auxiliary battery voltage at rest; if under 12.0 V replace the 12V battery, clear codes, road test.", 6),
    "U0100": (["lost communication with drive inverter", "multiple modules offline, U0100 present"],
              "Measure CAN bus termination (about 60 ohm across CAN-H/CAN-L); reseat the gateway connector; re-scan.", 7),
    "P0A80": (["replace hybrid battery warning", "range dropped sharply, P0A80"],
              "Read per-block voltages; if one block deviates beyond threshold, run capacity test on that block before deciding on pack service.", 8),
    "P0AA6": (["isolation fault after car wash", "HV isolation warning in wet weather"],
              "Dry the charge-port area and HV connectors, run the isolation resistance test again; inspect charge-port seal.", 6),
    "BMS_CELL_DRIFT": (["cell voltage drift alert on dash", "battery management reports cell imbalance"],
              "Run a full balance charge to 100% and let the pack balance overnight; recheck cell delta next morning.", 5),
    "CHG_PORT_LOCK": (["charge cable stuck in port", "cannot release charging connector"],
              "Use the manual release cable in the trunk, check the lock actuator for debris, re-test lock/unlock from the app.", 4),
    "TPMS_LOST": (["tire pressure sensor not detected", "TPMS warning after tire rotation"],
              "Relearn TPMS sensor IDs after rotation; replace sensor battery if one ID never appears.", 4),
    "HVAC_NO_HEAT": (["cabin heater blows cold", "heat pump not warming cabin"],
              "Check coolant level in the thermal loop and run the heat-pump self test; bleed air if level is low.", 6),
    "OTA_FAIL": (["software update failed at 50%", "update stuck, car asks to retry"],
              "Connect to stable Wi-Fi, keep car awake with charger connected, retry the update; if it fails twice collect logs.", 5),
    "KEY_NOT_DETECTED": (["key fob not detected intermittently", "car will not start, key not recognized"],
              "Replace key fob coin cell, use the backup start position on the center console, re-pair the phone key.", 4),
    "BRAKE_REGEN_LIM": (["regenerative braking limited message", "regen weaker than usual"],
              "Regen is limited when the pack is cold or near full; if persistent, check brake fluid level and ABS module codes.", 5),
    "CAMERA_BLOCKED": (["front camera blocked or blinded", "driver assist unavailable, camera blocked"],
              "Clean the windshield in front of the camera and check for condensation; recalibrate only if the warning persists.", 4),
}

NOVEL = {
    "P1F00": "unusual high-pitched whine from rear drive unit under load",
    "U0299": "intermittent loss of telemetry after aftermarket accessory install",
    "B2A10": "driver door handle does not present in freezing rain",
}

# Human technician resolutions for novel issues (synthetic), fed back into shared memory.
HUMAN_FIXES = {
    "P1F00": "Human technician: rear drive-unit whine traced to a worn reduction-gear bearing; replace bearing kit and re-test under load.",
    "U0299": "Human technician: telemetry drops caused by aftermarket accessory on the diagnostic bus; remove accessory and update gateway firmware.",
}

PARAPHRASE = [
    "Customer reports: {s}.",
    "Owner says {s}; please advise.",
    "Workshop ticket: {s}.",
    "Incoming case - {s}. Vehicle waiting in bay.",
    "{s}. Customer asks for a fix.",
]

AGENTS = ["diag-agent-a", "diag-agent-b", "diag-agent-c"]


def build():
    rng = random.Random(20261225)
    codes = list(ISSUES)
    seq = [(c, "first") for c in codes]
    seq.insert(4, ("P1F00", "novel"))
    seq.insert(10, ("U0299", "novel"))
    repeats = []
    for c in codes:
        for _ in range(rng.choice([1, 2, 2])):
            repeats.append((c, "repeat"))
    repeats.insert(3, ("P1F00", "repeat_after_human"))
    repeats.insert(9, ("U0299", "repeat_after_human"))
    repeats.append(("B2A10", "novel"))
    rng.shuffle(repeats)
    seq += repeats

    tickets = []
    for i, (code, kind) in enumerate(seq, 1):
        sym = rng.choice(ISSUES[code][0]) if code in ISSUES else NOVEL[code]
        text = rng.choice(PARAPHRASE).format(s=sym)
        if kind == "first" or rng.random() < 0.3:
            text += f" Scan tool code: {code}."
        tickets.append({
            "ticket_id": f"T{i:03d}",
            "assigned_agent": AGENTS[(i - 1) % len(AGENTS)],
            "text": text,
            "code": code,
            "kind": kind,
        })
    return tickets


def kb_markdown():
    lines = ["# EV service knowledge base (SYNTHETIC demo content)", "",
             "Illustrative diagnostic entries for the ContextCon prototype. Not manufacturer procedures.", ""]
    for code, (syms, fix, steps) in ISSUES.items():
        lines += [f"## Issue {code}", "",
                  f"Symptoms: {syms[0]}; {syms[1]}.", "",
                  f"Diagnostic steps: {steps} checks (read codes, confirm symptom, inspect related subsystem, verify fix).", "",
                  f"Recommended fix: {fix}", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    t = build()
    (HERE / "tickets.json").write_text(json.dumps(t, indent=2, ensure_ascii=False))
    (HERE / "knowledge_base.md").write_text(kb_markdown())
    (HERE / "gold_fixes.json").write_text(json.dumps(
        {"known": {c: v[1] for c, v in ISSUES.items()},
         "steps": {c: v[2] for c, v in ISSUES.items()},
         "novel": NOVEL, "human_fixes": HUMAN_FIXES}, indent=2))
    print(len(t), Counter(x["kind"] for x in t))
