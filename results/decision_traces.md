# Decision traces (Meko shared-memory run)

## T001 - diag-agent-a - solved_from_kb

- Ticket: Incoming case - power reduced message, code P0A1A stored. Vehicle waiting in bay. Scan tool code: P0A1A.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> diagnostic check 6 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Check 12V auxiliary battery voltage at rest; if under 12.0 V replace the 12V battery, clear codes, road test.

## T002 - diag-agent-b - solved_from_kb

- Ticket: Owner says multiple modules offline, U0100 present; please advise. Scan tool code: U0100.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> diagnostic check 6 -> diagnostic check 7 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Measure CAN bus termination (about 60 ohm across CAN-H/CAN-L); reseat the gateway connector; re-scan.
- Memory hits: P0A1A (0.277, by diag-agent-a)

## T003 - diag-agent-c - solved_from_kb

- Ticket: Incoming case - replace hybrid battery warning. Vehicle waiting in bay. Scan tool code: P0A80.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> diagnostic check 6 -> diagnostic check 7 -> diagnostic check 8 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Read per-block voltages; if one block deviates beyond threshold, run capacity test on that block before deciding on pack service.
- Memory hits: P0A1A (0.501, by diag-agent-a)

## T004 - diag-agent-a - solved_from_kb

- Ticket: Customer reports: isolation fault after car wash. Scan tool code: P0AA6.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> diagnostic check 6 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Dry the charge-port area and HV connectors, run the isolation resistance test again; inspect charge-port seal.
- Memory hits: P0A80 (0.45, by diag-agent-c); P0A1A (0.441, by diag-agent-a); U0100 (0.43, by diag-agent-b)

## T005 - diag-agent-b - escalated_human_resolved

- Ticket: Workshop ticket: unusual high-pitched whine from rear drive unit under load.
- Steps: triage: read ticket -> search memory -> search knowledge base -> escalate to human technician -> human fix written back to memory
- Answer: Human technician: rear drive-unit whine traced to a worn reduction-gear bearing; replace bearing kit and re-test under load.
- Memory hits: P0A1A (0.227, by diag-agent-a); P0A80 (0.212, by diag-agent-c)

## T006 - diag-agent-c - solved_from_kb

- Ticket: cell voltage drift alert on dash. Customer asks for a fix. Scan tool code: BMS_CELL_DRIFT.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Run a full balance charge to 100% and let the pack balance overnight; recheck cell delta next morning.
- Memory hits: U0100 (0.271, by diag-agent-b); P0A80 (0.218, by diag-agent-c); P1F00 (0.213, by diag-agent-b)

## T007 - diag-agent-a - solved_from_kb

- Ticket: Workshop ticket: charge cable stuck in port. Scan tool code: CHG_PORT_LOCK.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Use the manual release cable in the trunk, check the lock actuator for debris, re-test lock/unlock from the app.
- Memory hits: P0A80 (0.416, by diag-agent-c); P0A1A (0.396, by diag-agent-a); U0100 (0.365, by diag-agent-b)

## T008 - diag-agent-b - solved_from_kb

- Ticket: Owner says TPMS warning after tire rotation; please advise. Scan tool code: TPMS_LOST.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Relearn TPMS sensor IDs after rotation; replace sensor battery if one ID never appears.
- Memory hits: BMS_CELL_DRIFT (0.348, by diag-agent-c); P0A1A (0.332, by diag-agent-a); P1F00 (0.309, by diag-agent-b)

## T009 - diag-agent-c - solved_from_kb

- Ticket: Incoming case - heat pump not warming cabin. Vehicle waiting in bay. Scan tool code: HVAC_NO_HEAT.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> diagnostic check 6 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Check coolant level in the thermal loop and run the heat-pump self test; bleed air if level is low.
- Memory hits: P0A1A (0.365, by diag-agent-a); P0A80 (0.35, by diag-agent-c); U0100 (0.34, by diag-agent-b)

## T010 - diag-agent-a - solved_from_kb

- Ticket: Workshop ticket: update stuck, car asks to retry. Scan tool code: OTA_FAIL.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Connect to stable Wi-Fi, keep car awake with charger connected, retry the update; if it fails twice collect logs.
- Memory hits: U0100 (0.499, by diag-agent-b); P0A1A (0.484, by diag-agent-a); P0A80 (0.426, by diag-agent-c)

## T011 - diag-agent-b - escalated_human_resolved

- Ticket: Owner says intermittent loss of telemetry after aftermarket accessory install; please advise. Scan tool code: U0299.
- Steps: triage: read ticket -> search memory -> search knowledge base -> escalate to human technician -> human fix written back to memory
- Answer: Human technician: telemetry drops caused by aftermarket accessory on the diagnostic bus; remove accessory and update gateway firmware.
- Memory hits: OTA_FAIL (0.433, by diag-agent-a); P0A1A (0.402, by diag-agent-a); P0A80 (0.372, by diag-agent-c)

## T012 - diag-agent-c - solved_from_kb

- Ticket: key fob not detected intermittently. Customer asks for a fix. Scan tool code: KEY_NOT_DETECTED.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Replace key fob coin cell, use the backup start position on the center console, re-pair the phone key.
- Memory hits: P0A1A (0.434, by diag-agent-a); CHG_PORT_LOCK (0.388, by diag-agent-a); P0A80 (0.361, by diag-agent-c)

## T013 - diag-agent-a - solved_from_kb

- Ticket: regen weaker than usual. Customer asks for a fix. Scan tool code: BRAKE_REGEN_LIM.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Regen is limited when the pack is cold or near full; if persistent, check brake fluid level and ABS module codes.
- Memory hits: U0100 (0.372, by diag-agent-b); P0A80 (0.362, by diag-agent-c); U0299 (0.323, by diag-agent-b)

## T014 - diag-agent-b - solved_from_kb

- Ticket: Workshop ticket: front camera blocked or blinded. Scan tool code: CAMERA_BLOCKED.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Clean the windshield in front of the camera and check for condensation; recalibrate only if the warning persists.

## T015 - diag-agent-c - reused

- Ticket: car will not start, key not recognized. Customer asks for a fix.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Replace key fob coin cell, use the backup start position on the center console, re-pair the phone key.
- Reused fix learned by **diag-agent-c** on ticket T012 (similarity 0.4)
- Memory hits: KEY_NOT_DETECTED (0.556, by diag-agent-c); P0A1A (0.429, by diag-agent-a); P0A80 (0.327, by diag-agent-c)

## T016 - diag-agent-a - solved_from_kb

- Ticket: Owner says cannot release charging connector; please advise.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Use the manual release cable in the trunk, check the lock actuator for debris, re-test lock/unlock from the app.
- Memory hits: CHG_PORT_LOCK (0.132, by diag-agent-a)

## T017 - diag-agent-b - reused

- Ticket: cell voltage drift alert on dash. Customer asks for a fix. Scan tool code: BMS_CELL_DRIFT.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Run a full balance charge to 100% and let the pack balance overnight; recheck cell delta next morning.
- Reused fix learned by **diag-agent-c** on ticket T006 (similarity 0.9541391234662776)
- Memory hits: BMS_CELL_DRIFT (0.954, by diag-agent-c); TPMS_LOST (0.389, by diag-agent-b); U0299 (0.366, by diag-agent-b)

## T018 - diag-agent-c - reused

- Ticket: Incoming case - generator control module warning after cold start. Vehicle waiting in bay. Scan tool code: P0A1A.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Check 12V auxiliary battery voltage at rest; if under 12.0 V replace the 12V battery, clear codes, road test.
- Reused fix learned by **diag-agent-a** on ticket T001 (similarity 0.6363211294655884)
- Memory hits: P0A1A (0.636, by diag-agent-a); P0A80 (0.564, by diag-agent-c); HVAC_NO_HEAT (0.376, by diag-agent-c)

## T019 - diag-agent-a - reused

- Ticket: Owner says tire pressure sensor not detected; please advise.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Relearn TPMS sensor IDs after rotation; replace sensor battery if one ID never appears.
- Reused fix learned by **diag-agent-b** on ticket T008 (similarity 0.5)
- Memory hits: TPMS_LOST (0.684, by diag-agent-b); P0A80 (0.272, by diag-agent-c); BRAKE_REGEN_LIM (0.23, by diag-agent-a)

## T020 - diag-agent-b - solved_from_kb

- Ticket: Workshop ticket: driver assist unavailable, camera blocked.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Clean the windshield in front of the camera and check for condensation; recalibrate only if the warning persists.
- Memory hits: U0100 (0.325, by diag-agent-b); U0299 (0.308, by diag-agent-b); P0A1A (0.287, by diag-agent-a)

## T021 - diag-agent-c - reused

- Ticket: Customer reports: cannot release charging connector.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Use the manual release cable in the trunk, check the lock actuator for debris, re-test lock/unlock from the app.
- Reused fix learned by **diag-agent-a** on ticket T016 (similarity 1.0)
- Memory hits: CHG_PORT_LOCK (0.6, by diag-agent-a); P0A1A (0.273, by diag-agent-a); CHG_PORT_LOCK (0.264, by diag-agent-a)

## T022 - diag-agent-a - solved_from_kb

- Ticket: Customer reports: regenerative braking limited message.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Regen is limited when the pack is cold or near full; if persistent, check brake fluid level and ABS module codes.
- Memory hits: P0A80 (0.306, by diag-agent-c); P1F00 (0.286, by diag-agent-b); BRAKE_REGEN_LIM (0.285, by diag-agent-a)

## T023 - diag-agent-b - reused

- Ticket: Workshop ticket: regenerative braking limited message.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Regen is limited when the pack is cold or near full; if persistent, check brake fluid level and ABS module codes.
- Reused fix learned by **diag-agent-a** on ticket T022 (similarity 1.0)
- Memory hits: BRAKE_REGEN_LIM (0.683, by diag-agent-a); U0299 (0.202, by diag-agent-b); BRAKE_REGEN_LIM (0.197, by diag-agent-a)

## T024 - diag-agent-c - reused

- Ticket: key fob not detected intermittently. Customer asks for a fix. Scan tool code: KEY_NOT_DETECTED.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Replace key fob coin cell, use the backup start position on the center console, re-pair the phone key.
- Reused fix learned by **diag-agent-c** on ticket T012 (similarity 0.8978936593763369)
- Memory hits: KEY_NOT_DETECTED (0.898, by diag-agent-c); P0A1A (0.434, by diag-agent-a); CHG_PORT_LOCK (0.388, by diag-agent-a)

## T025 - diag-agent-a - solved_from_kb

- Ticket: Customer reports: range dropped sharply, P0A80.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> diagnostic check 6 -> diagnostic check 7 -> diagnostic check 8 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Read per-block voltages; if one block deviates beyond threshold, run capacity test on that block before deciding on pack service.
- Memory hits: U0299 (0.395, by diag-agent-b); P0A1A (0.363, by diag-agent-a); U0100 (0.318, by diag-agent-b)

## T026 - diag-agent-b - solved_from_kb

- Ticket: Workshop ticket: software update failed at 50%.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Connect to stable Wi-Fi, keep car awake with charger connected, retry the update; if it fails twice collect logs.
- Memory hits: OTA_FAIL (0.629, by diag-agent-a); P0A80 (0.273, by diag-agent-c); BMS_CELL_DRIFT (0.268, by diag-agent-c)

## T027 - diag-agent-c - reused

- Ticket: Incoming case - multiple modules offline, U0100 present. Vehicle waiting in bay.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Measure CAN bus termination (about 60 ohm across CAN-H/CAN-L); reseat the gateway connector; re-scan.
- Reused fix learned by **diag-agent-b** on ticket T002 (similarity 1.0)
- Memory hits: U0100 (0.702, by diag-agent-b); P0A1A (0.465, by diag-agent-a); P0A80 (0.457, by diag-agent-c)

## T028 - diag-agent-a - reused

- Ticket: unusual high-pitched whine from rear drive unit under load. Customer asks for a fix.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Human technician: rear drive-unit whine traced to a worn reduction-gear bearing; replace bearing kit and re-test under load.
- Reused fix learned by **diag-agent-b** on ticket T005 (similarity 1.0)
- Memory hits: P1F00 (0.881, by diag-agent-b); P0A1A (0.283, by diag-agent-a); P0A80 (0.229, by diag-agent-c)

## T029 - diag-agent-b - reused

- Ticket: Customer reports: intermittent loss of telemetry after aftermarket accessory install.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Human technician: telemetry drops caused by aftermarket accessory on the diagnostic bus; remove accessory and update gateway firmware.
- Reused fix learned by **diag-agent-b** on ticket T011 (similarity 1.0)
- Memory hits: U0299 (0.881, by diag-agent-b); TPMS_LOST (0.361, by diag-agent-b); OTA_FAIL (0.345, by diag-agent-a)

## T030 - diag-agent-c - solved_from_kb

- Ticket: Incoming case - HV isolation warning in wet weather. Vehicle waiting in bay.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> diagnostic check 6 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Dry the charge-port area and HV connectors, run the isolation resistance test again; inspect charge-port seal.
- Memory hits: P0A80 (0.607, by diag-agent-c); P0A1A (0.412, by diag-agent-a); HVAC_NO_HEAT (0.388, by diag-agent-c)

## T031 - diag-agent-a - reused

- Ticket: Incoming case - HV isolation warning in wet weather. Vehicle waiting in bay.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Dry the charge-port area and HV connectors, run the isolation resistance test again; inspect charge-port seal.
- Reused fix learned by **diag-agent-c** on ticket T030 (similarity 1.0)
- Memory hits: P0AA6 (0.866, by diag-agent-c); P0A80 (0.598, by diag-agent-c); P0A1A (0.402, by diag-agent-a)

## T032 - diag-agent-b - reused

- Ticket: Incoming case - multiple modules offline, U0100 present. Vehicle waiting in bay. Scan tool code: U0100.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Measure CAN bus termination (about 60 ohm across CAN-H/CAN-L); reseat the gateway connector; re-scan.
- Reused fix learned by **diag-agent-b** on ticket T002 (similarity 0.7174434422462435)
- Memory hits: U0100 (0.717, by diag-agent-b); U0299 (0.479, by diag-agent-b); P0A1A (0.415, by diag-agent-a)

## T033 - diag-agent-c - escalated_open

- Ticket: driver door handle does not present in freezing rain. Customer asks for a fix.
- Steps: triage: read ticket -> search memory -> search knowledge base -> escalate to human technician
- Answer: Escalated to human technician; no resolution recorded yet.
- Memory hits: P0AA6 (0.209, by diag-agent-c)

## T034 - diag-agent-a - reused

- Ticket: heat pump not warming cabin. Customer asks for a fix.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Check coolant level in the thermal loop and run the heat-pump self test; bleed air if level is low.
- Reused fix learned by **diag-agent-c** on ticket T009 (similarity 1.0)
- Memory hits: HVAC_NO_HEAT (0.809, by diag-agent-c); P0A1A (0.27, by diag-agent-a); CAMERA_BLOCKED (0.256, by diag-agent-b)

## T035 - diag-agent-b - solved_from_kb

- Ticket: Owner says cabin heater blows cold; please advise.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> diagnostic check 6 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Check coolant level in the thermal loop and run the heat-pump self test; bleed air if level is low.
- Memory hits: HVAC_NO_HEAT (0.353, by diag-agent-c); CAMERA_BLOCKED (0.296, by diag-agent-b); P1F00 (0.244, by diag-agent-b)

## T036 - diag-agent-c - solved_from_kb

- Ticket: Workshop ticket: power reduced message, code P0A1A stored.
- Steps: triage: read ticket -> search memory -> search knowledge base -> diagnostic check 1 -> diagnostic check 2 -> diagnostic check 3 -> diagnostic check 4 -> diagnostic check 5 -> diagnostic check 6 -> submit candidate fix for human review -> reviewer approved fix
- Answer: Check 12V auxiliary battery voltage at rest; if under 12.0 V replace the 12V battery, clear codes, road test.

## T037 - diag-agent-a - reused

- Ticket: Customer reports: front camera blocked or blinded.
- Steps: triage: read ticket -> search memory -> reuse known fix
- Answer: Clean the windshield in front of the camera and check for condensation; recalibrate only if the warning persists.
- Reused fix learned by **diag-agent-b** on ticket T014 (similarity 1.0)
- Memory hits: CAMERA_BLOCKED (0.651, by diag-agent-b); P0A80 (0.265, by diag-agent-a); P0A1A (0.254, by diag-agent-a)
