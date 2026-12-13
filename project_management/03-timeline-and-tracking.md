# 3. Workflow, Progress Tracking & Blocking Points

## 3.1 Methodology: Lightweight Kanban

We utilized a Kanban-style workflow to manage tasks. Because development was exploratory and heavily dependent on discovering framework constraints, a flexible pull-based board proved far more effective than a rigid Gantt schedule.

| Backlog | To Do | In Progress | Testing / Review | Done |
| :--- | :--- | :--- | :--- | :--- |
| Future enhancements, visual polish, and non-critical refinements | Prioritized tasks queued for the active iteration | Features currently under active development | Features undergoing integration checks and play-testing | Verified, integrated, and stable features |

Tasks were prioritized strictly by **technical dependency** (e.g., navigation nodes had to be verified before ghost AI pathfinding could begin).

## 3.2 Retrospective Development Phases

The project progressed through eight sequential phases. *(Note: Phases represent the actual chronological sequence of execution rather than pre-scheduled calendar deadlines.)*

1. **Research & Reference Analysis:** Deconstructed original Pac-Man mechanics, entity states, and game-loop structure.
2. **Framework Onboarding:** Explored Pygame rendering, event handling, and frame-rate management.
3. **Maze & Navigation Foundation:** Integrated the 42 maze-generation package and mapped navigable nodes onto the generated grid.
4. **Core Movement Mechanics:** Implemented grid-aligned movement for Pac-Man and baseline pathing for ghosts.
5. **Visual Asset Integration:** Replaced placeholders with character sprites and custom maze color palettes.
6. **Ghost State Machine:** Implemented `SPAWN`, `CHASE/SCATTER`, `FRIGHTENED`, and `EATEN` (eyes returning to base) behaviors.
7. **Animation & Polish:** Added directional mouth animations for Pac-Man and dynamic eye tracking for entities.
8. **System Integration & Balancing:** Conducted iterative play-testing to resolve state conflicts and tune level difficulty.

## 3.3 Completed Milestones

* [x] 42 maze generator integration and node-graph mapping.
* [x] Player and ghost movement mechanics.
* [x] Multi-state ghost AI and return-to-spawn logic.
* [x] Sprite rendering and custom maze visual themes.
* [x] Character animations (mouth and eye states).
* [x] Evaluation cheat modes and visual effects.
* [x] End-to-end play-testing and gameplay balancing.

## 3.4 Technical Blocking Points

During development, the team encountered four primary technical bottlenecks:

1. **Adapting the Ghost-House Architecture:** Classic Pac-Man relies on a single central ghost house with unified exit/re-entry rules. Our design required ghosts to initialize in separate positions/corners, invalidating standard spawn assumptions and requiring custom state-reset logic.
2. **Balancing Shared Infrastructure vs. Distinct AI:** Ensuring all ghosts adhered to the same node-navigation rules without losing their individual behavioral identities required repeated tuning.
3. **Cheat-Mode Side Effects:** Introducing evaluation shortcuts (such as state overrides) risked desynchronizing active timers and entity states, requiring careful isolation from standard game loops.
4. **Framework Learning Curve:** Discovering Pygame limitations mid-development occasionally forced refactoring of earlier rendering and collision implementations.

## 3.5 Retrospective & Lessons Learned

* **What Went Well:** Building the application in strict dependency layers—starting with a classic reference and a shared node graph—prevented catastrophic integration failures later in the project. Kanban allowed us to pivot immediately when play-testing exposed mechanics flaws.
* **Areas for Improvement:** While our iterative testing caught critical bugs, future projects would benefit from more granular logging during development—specifically recording exact task completion dates, formal test-run logs.
