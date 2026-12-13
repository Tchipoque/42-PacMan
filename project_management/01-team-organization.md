# 1. Team Organization & Collaboration

## 1.1 Team Roles and Responsibilities

Development was divided across core system architecture and visual/evaluation features, with continuous cross-integration required between both domains.

| Member | Primary Responsibilities |
| :--- | :--- |
| **etchipoq** | **Core Engine & Mechanics:** Maze implementation, 42 maze-generator integration, node-based navigation graph, player and ghost movement logic, and entity state coordination. |
| **fomanca** | **Visuals, Polish & Tooling:** Character sprites, maze color schemes, entity animations, visual effects, and evaluation cheat-mode implementation. |

## 1.2 Coordination and Decision-Making

Because Pygame and game-loop architecture were new to the team, technical decisions were made iteratively rather than fixed upfront. Decisions were guided by three criteria:

1. Compliance with 42 subject requirements.
2. Technical constraints discovered during prototyping.
3. Gameplay behavior observed during play-testing.

While initial feature development was split by domain, core systems (navigation, state machines, rendering, and cheat overrides) were tightly coupled. As a result, all major feature additions required joint integration reviews to ensure system-wide consistency.

## 1.3 Issue Resolution & Conflict Management

* **Technical Issues:** Defects were handled through root-cause analysis across interacting systems. When a bug appeared (e.g., erratic ghost pathfinding or invalid state transitions), the team reproduced the behavior, isolated the conflicting logic between navigation and state machines, patched the code, and verified the fix via play-testing.
* **Team Dynamics:** No interpersonal conflicts occurred during development. All friction points were strictly technical, centered around integrating independent modules and adapting classic game rules to custom project constraints.
