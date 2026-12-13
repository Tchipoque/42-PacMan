# 2. Project Analysis & Architectural Choices

## 2.1 Reference-First Prototyping

Rather than designing custom mechanics from scratch, we began by analyzing and recreating the core mechanics of the original Pac-Man.

* **Rationale:** Establishing a proven baseline allowed us to understand the interactions between grid movement, collision detection, entity states, and the main game loop before introducing custom requirements.
* **Trade-off:** While recreating classic behavior first required additional upfront effort, it prevented architectural dead-ends when we later integrated the 42 maze generator and custom spawn rules.

## 2.2 Iterative Architecture Over Upfront Design

Because the team had no prior experience with Pygame, locking in rigid technical specifications at day one carried a high risk of rework. Instead, we adopted an incremental build strategy:

1. Validate core movement and collision physics using minimal placeholder graphics.
2. Map out hard dependencies between the maze generator, navigation nodes, and entities.
3. Layer visual assets, animations, and state machines onto verified mechanics.
4. Tune game balance based on empirical play-testing rather than theoretical assumptions.

## 2.3 Shared Node-Based Navigation Foundation

A critical architectural decision was decoupling movement logic from raw pixel coordinates by building a **node-based navigation layer** over the generated maze.

* **Benefit:** Both Pac-Man and the four ghosts query the same underlying node graph for valid intersections and pathing, ensuring consistent boundary enforcement while allowing each entity to execute distinct movement rules and AI behaviors.
