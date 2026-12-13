# 4. Risk Analysis & Mitigation

Risk management was treated as a continuous process throughout development. Most critical issues surfaced during system integration and play-testing, where they were mitigated through reproduction, root-cause isolation, and iterative patching.

| Risk / Challenge | Potential Impact | Mitigation & Response Strategy |
| :--- | :--- | :--- |
| **Pygame & Game-Dev Learning Curve** | Delayed delivery and suboptimal architectural choices. | Modeled core mechanics after the original Pac-Man to reduce design ambiguity and built features incrementally. |
| **Maze Generator & Navigation Mismatch** | Entities clipping through walls, getting stuck, or failing to find valid paths. | Built an abstraction layer of navigable nodes mapped directly to the generated maze grid and verified traversal early. |
| **Custom Ghost Spawn Arrangement** | Legacy "shared ghost-house" logic breaking when ghosts spawn in separate corners. | Redesigned spawn and home-return coordinates to support distributed starting positions. |
| **Premature Ghost State Transitions** | Eaten ghosts reverting to active state before reaching their designated reset point. | Isolated `EATEN` state exit conditions to strictly verify target coordinate arrival before resetting behavior. |
| **Unbalanced Difficulty / Erratic AI** | Unwinnable levels or unpredictable ghost clustering ruining playability. | Conducted repeated play-test sessions to tune ghost speeds, state timers, and targeting logic. |
| **Cross-System Desynchronization** | Visuals, animations, movement, and cheat modes falling out of sync during state changes. | Enforced incremental integration and full-loop regression testing after every major feature merge. |
| **Evaluation Demonstration Bottlenecks** | Evaluators unable to easily trigger edge-case mechanics (e.g., specific ghost states) during live defense. | Implemented dedicated cheat modes to trigger specific game states on demand for evaluation purposes. |
