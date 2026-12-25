# EV service knowledge base (SYNTHETIC demo content)

Illustrative diagnostic entries for the ContextCon prototype. Not manufacturer procedures.

## Issue P0A1A

Symptoms: generator control module warning after cold start; power reduced message, code P0A1A stored.

Diagnostic steps: 6 checks (read codes, confirm symptom, inspect related subsystem, verify fix).

Recommended fix: Check 12V auxiliary battery voltage at rest; if under 12.0 V replace the 12V battery, clear codes, road test.

## Issue U0100

Symptoms: lost communication with drive inverter; multiple modules offline, U0100 present.

Diagnostic steps: 7 checks (read codes, confirm symptom, inspect related subsystem, verify fix).

Recommended fix: Measure CAN bus termination (about 60 ohm across CAN-H/CAN-L); reseat the gateway connector; re-scan.

## Issue P0A80

Symptoms: replace hybrid battery warning; range dropped sharply, P0A80.

Diagnostic steps: 8 checks (read codes, confirm symptom, inspect related subsystem, verify fix).

Recommended fix: Read per-block voltages; if one block deviates beyond threshold, run capacity test on that block before deciding on pack service.

## Issue P0AA6

Symptoms: isolation fault after car wash; HV isolation warning in wet weather.

Diagnostic steps: 6 checks (read codes, confirm symptom, inspect related subsystem, verify fix).

Recommended fix: Dry the charge-port area and HV connectors, run the isolation resistance test again; inspect charge-port seal.

## Issue BMS_CELL_DRIFT

Symptoms: cell voltage drift alert on dash; battery management reports cell imbalance.

Diagnostic steps: 5 checks (read codes, confirm symptom, inspect related subsystem, verify fix).

Recommended fix: Run a full balance charge to 100% and let the pack balance overnight; recheck cell delta next morning.

## Issue CHG_PORT_LOCK

Symptoms: charge cable stuck in port; cannot release charging connector.

Diagnostic steps: 4 checks (read codes, confirm symptom, inspect related subsystem, verify fix).

Recommended fix: Use the manual release cable in the trunk, check the lock actuator for debris, re-test lock/unlock from the app.

## Issue TPMS_LOST

Symptoms: tire pressure sensor not detected; TPMS warning after tire rotation.

Diagnostic steps: 4 checks (read codes, confirm symptom, inspect related subsystem, verify fix).

Recommended fix: Relearn TPMS sensor IDs after rotation; replace sensor battery if one ID never appears.

## Issue HVAC_NO_HEAT

Symptoms: cabin heater blows cold; heat pump not warming cabin.

Diagnostic steps: 6 checks (read codes, confirm symptom, inspect related subsystem, verify fix).

Recommended fix: Check coolant level in the thermal loop and run the heat-pump self test; bleed air if level is low.

## Issue OTA_FAIL

Symptoms: software update failed at 50%; update stuck, car asks to retry.

Diagnostic steps: 5 checks (read codes, confirm symptom, inspect related subsystem, verify fix).

Recommended fix: Connect to stable Wi-Fi, keep car awake with charger connected, retry the update; if it fails twice collect logs.

## Issue KEY_NOT_DETECTED

Symptoms: key fob not detected intermittently; car will not start, key not recognized.

Diagnostic steps: 4 checks (read codes, confirm symptom, inspect related subsystem, verify fix).

Recommended fix: Replace key fob coin cell, use the backup start position on the center console, re-pair the phone key.

## Issue BRAKE_REGEN_LIM

Symptoms: regenerative braking limited message; regen weaker than usual.

Diagnostic steps: 5 checks (read codes, confirm symptom, inspect related subsystem, verify fix).

Recommended fix: Regen is limited when the pack is cold or near full; if persistent, check brake fluid level and ABS module codes.

## Issue CAMERA_BLOCKED

Symptoms: front camera blocked or blinded; driver assist unavailable, camera blocked.

Diagnostic steps: 4 checks (read codes, confirm symptom, inspect related subsystem, verify fix).

Recommended fix: Clean the windshield in front of the camera and check for condensation; recalibrate only if the warning persists.
