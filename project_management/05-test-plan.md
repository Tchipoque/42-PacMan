# 5. Acceptance Test Plan & Defect Log

## 5.1 Testing Methodology

Quality assurance was conducted through structured, iterative manual play-testing rather than an automated unit-test suite. After each feature integration, the team executed full gameplay sessions to verify system stability, edge-case transitions, and overall game balance.

## 5.2 Functional Acceptance Matrix

| Test Area | Verification Criteria | Status / Outcome |
| :--- | :--- | :--- |
| **Maze Generation** | Game initializes cleanly using layouts produced by the 42 maze generator. | **Verified** during integration testing. |
| **Node Navigation** | Player and ghosts traverse intersections smoothly without wall clipping or deadlocks. | **Verified** and refined across multiple map layouts. |
| **Player Movement** | Responsive directional input buffering and grid alignment for Pac-Man. | **Verified** via repeated gameplay sessions. |
| **Ghost AI & Movement** | Ghosts navigate the maze independently while maintaining distinct behavioral patterns. | **Verified**; initial pathing anomalies patched. |
| **Spawn Arrangement** | Ghosts initialize at distributed starting positions rather than a single shared house. | **Verified** after custom spawn refactor. |
| **Ghost State Machine** | Seamless transitions across `SPAWN`, `FRIGHTENED`, `EATEN`, and return-to-base states. | **Verified**; return-state bug identified and resolved. |
| **Visuals & Animations** | Sprites, maze palettes, directional mouth animation, and eye tracking render accurately. | **Verified** via visual inspection during play. |
| **Evaluation Cheat Modes** | Cheat triggers function reliably without crashing or corrupting core game states. | **Verified** under edge-case conditions. |
| **Game Balance** | Levels are completable and difficulty scales fairly without impossible scenarios. | **Verified** and tuned via iterative play-testing. |

## 5.3 Resolved Defects Log

1. **DEF-01 — Premature Return-State Reset:**
   * *Symptom:* Eaten ghosts reverted to normal chase behavior before reaching their designated reset location due to legacy shared-house assumptions.
   * *Resolution:* Updated target-arrival checks to match the distributed spawn architecture before resetting ghost states.
2. **DEF-02 — Ghost Pathing & Behavioral Conflicts:**
   * *Symptom:* Overlapping movement rules caused erratic direction reversals at specific intersections.
   * *Resolution:* Standardized node-decision rules and refined individual ghost targeting logic.
3. **DEF-03 — Excessive Early-Level Difficulty:**
   * *Symptom:* Initial speed and state-timer configurations made clearing standard mazes unreasonably difficult.
   * *Resolution:* Rebalanced entity movement speeds and frightened-state durations based on play-test feedback.
4. **DEF-04 — Visual & State Desynchronization:**
   * *Symptom:* Rapid state changes (e.g., eating multiple ghosts or activating cheats) temporarily desynced sprite animations from underlying entity states.
   * *Resolution:* Synchronized animation state lookups directly with the authoritative entity state machine.


