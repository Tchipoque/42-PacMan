# Project Management

*This document describes how the Pac-Man project was organised, tracked, tested, and improved.*

## 1. Project Overview

The project was developed by **fomanca** and **etchipoq** as part of the 42 curriculum. The goal was to build a playable Pac-Man game in Python using Pygame, while adapting the original game's mechanics to the requirements of the subject.

We chose to begin by studying and recreating the core experience of the original Pac-Man. This gave us a practical reference for understanding the maze, grid-based movement, player and ghost behaviour, and the relationship between the different game systems. Once the foundations were understood, we integrated the maze-generation package provided by the 42 curriculum and adapted the implementation to our own game.

The project was developed iteratively. We used a **Kanban-style workflow** because the work involved learning unfamiliar tools, discovering technical constraints, and adjusting priorities as implementation progressed. Tasks were moved forward according to dependencies and the issues discovered during testing, rather than following a rigid schedule.

## 2. Project Organisation and Workflow

### 2.1 Chosen Method: Kanban

We used a lightweight Kanban approach to organise the work. This was more suitable than a fixed Gantt schedule because the project was exploratory: Pygame was new to us, and some implementation decisions could only be made after testing the previous feature.

The board was organised around these stages:

| Backlog | To Do | In Progress | Testing / Review | Done |
|---|---|---|---|---|
| Improvements and remaining refinements | Tasks selected for the next iteration | Tasks currently being implemented | Features being checked and bugs being investigated | Completed and integrated features |

Tasks were prioritised by technical dependency. For example, movement required a maze representation and navigable nodes; ghost behaviour depended on the same movement and navigation foundations.

### 2.2 Development Phases

The work progressed through the following broad phases. This is a retrospective summary of the actual development sequence, not a claim that each phase had a fixed planned date.

1. **Research and reference:** Studied the original Pac-Man to understand its main mechanics and overall game loop.
2. **Framework familiarisation:** Explored Pygame and the tools needed to build the game.
3. **Maze and navigation foundation:** Implemented the maze, integrated the 42 maze-generation package, and created nodes so game entities could navigate the maze.
4. **Core entities and movement:** Implemented Pac-Man and the ghosts, connecting their movement and behaviour to the maze and node system.
5. **Visual integration:** Added the Pac-Man and ghost graphics, followed by maze colours and visual elements.
6. **Ghost states and behaviour:** Implemented ghost states including spawn, frightened, eaten, and eyes/return behaviour.
7. **Animation and polish:** Added animation details such as Pac-Man's mouth movement and the movement/animation of the characters' eyes.
8. **Integration and testing:** Repeatedly played the game, identified defects and balancing issues, and adjusted behaviour so the systems worked together.

### 2.3 Progress Tracking

Progress was tracked through implementation, integration, and repeated play-testing. Since the project was exploratory, priorities changed when testing exposed issues or when one system depended on changes in another.

The main completed milestones reported by the team were:

- Maze generation and navigation-node integration.
- Pac-Man and ghost movement.
- Ghost states and return behaviour.
- Character sprites and maze visual design.
- Character animations.
- Cheat-mode and visual-effect work.
- Repeated gameplay testing and bug fixing.

For future maintenance, new work should be added to the Backlog, prioritised, moved to In Progress, and only marked Done after integration and a relevant test.

## 3. Project Analysis and Key Choices

### 3.1 Starting from the Original Pac-Man

We decided to use the original Pac-Man as our initial reference rather than immediately designing a completely different game. This gave us a clear model for understanding how the maze, player, ghosts, collisions, and game flow should interact.

Although this route may have taken longer, it helped us understand the underlying mechanics before introducing our own adaptations. We then adjusted the design to meet the subject's requirements and added our own visual and gameplay elements.

### 3.2 Iterative Development

We did not define every technical decision at the beginning. Pygame and several aspects of game development were new to us, so we made decisions as we learned more about the framework and tested the implementation.

This approach allowed us to:
- Validate the core mechanics before adding visual complexity.
- Identify dependencies between the maze, nodes, player, and ghosts.
- Adapt the original mechanics to the required game design.
- Refine the game based on actual gameplay rather than assumptions.

### 3.3 Shared Navigation Foundation

A key architectural choice was to make the maze and its nodes the foundation for entity movement. Pac-Man and the ghosts needed to interact with the same maze while still having different movement rules and behaviours. This made synchronisation between the entities an important part of development.

## 4. Risk Analysis and Mitigation

| Risk / Challenge | Potential impact | Mitigation / response |
|---|---|---|
| Learning Pygame and unfamiliar game-development concepts | Slower progress and uncertain implementation choices | Used the original Pac-Man as a reference, learned the framework progressively, and implemented the game in stages. |
| Integrating the generated maze with entity navigation | Player or ghosts could move incorrectly or become unable to navigate | Built a node-based navigation structure and tested movement against the generated maze. |
| Adapting the original ghost-house ("home") behaviour | Ghosts could share the original house rules even though the project required them to start in separate positions/corners | Changed the original arrangement and adapted spawn and return behaviour to the project's design. |
| Ghost state transitions after being eaten | A ghost could return to its normal behaviour too early or at the wrong location | Tested the eaten/eyes and return-to-home behaviour; corrected the issue so the state transition followed the intended return behaviour. |
| Ghost behaviour and game difficulty | Ghosts could behave unpredictably or make a level excessively difficult | Repeatedly played the game, observed ghost behaviour, and adjusted the implementation and gameplay balance. |
| Integrating independent systems | Movement, states, visuals, and effects could become inconsistent | Integrated features progressively and tested the complete game repeatedly. |
| Evaluation requiring demonstration of specific features | Some mechanics could be difficult for a reviewer to reach during normal gameplay | Added cheat-mode functionality to make relevant gameplay situations easier to demonstrate during evaluation. |

Risk management was continuous. The most significant issues were discovered during integration and gameplay testing, so mitigation usually involved reproducing the behaviour, identifying the responsible interaction, changing the implementation, and testing again.

## 5. Team Organisation

The project was developed collaboratively by **fomanca** and **etchipoq**. Responsibilities were divided by the main areas of implementation, while integration required both parts to work together.

| Team member | Main responsibilities |
|---|---|
| **etchipoq** | Initial core implementation: maze and maze-generator integration, navigation nodes, Pac-Man and ghost movement, and the coordination of entity behaviours within the maze. |
| **fomanca** | Cheat-mode implementation, visual development, special effects, and visual refinements. |

### 5.1 Coordination and Decision-Making

The implementation was developed iteratively. Decisions were made according to the requirements of the subject, the technical needs of the game, and the results observed during testing.

Because the systems were interconnected, the division of responsibilities did not remove the need for integration. Changes to movement, ghost states, visuals, or cheat modes had to be checked against the behaviour of the complete game.

### 5.2 Handling Issues

When an issue appeared, we investigated how the relevant systems interacted, made the necessary changes, and tested the game again. This was particularly important for ghost behaviour, where navigation, state transitions, and the ghost-house design affected one another.

## 6. Acceptance Test Plan

Testing was primarily performed through repeated gameplay sessions. We used these sessions to check whether the main systems worked together, identify bugs, and assess whether the game was playable.

The following table summarises the areas checked during development. It is a high-level record; it does not claim that a formal automated test suite was used.

| Feature / area | What was checked | Development outcome |
|---|---|---|
| Maze generation | The game could use the generated maze as its play area. | Tested during gameplay and integration. |
| Node navigation | Pac-Man and ghosts could navigate the maze using the node structure. | Tested and refined during implementation. |
| Pac-Man movement | Player movement worked within the maze. | Tested during repeated gameplay. |
| Ghost movement and behaviour | Ghosts moved within the maze and retained their distinct behaviours. | Tested; behaviour issues were found and corrected. |
| Ghost-house / spawn arrangement | Ghosts used the adapted starting arrangement rather than relying on the original shared-house setup. | Adapted and tested. |
| Ghost state transitions | Spawn, frightened, eaten/eyes, and return behaviour worked together. | A return-state bug was found and fixed. |
| Visuals and animations | Character sprites, maze colours, mouth animation, and eye movement appeared during gameplay. | Integrated and checked visually. |
| Cheat modes | Evaluation-oriented cheats could be used to facilitate testing and demonstration. | Implemented and checked during development. |
| Overall gameplay difficulty | Levels could be completed and ghost behaviour did not make progression unreasonably difficult. | Repeatedly play-tested and adjusted. |

### 6.1 Defects Found and Corrected

The main defects and issues encountered during testing included:

- **Ghost return-state issue:** In the original game, an eaten ghost returned to its normal state after reaching the home area. The first implementation did not handle the adapted home arrangement correctly. We changed the behaviour so the ghost's state transition matched the new design.
- **Ghost behaviour issues:** Several problems appeared while tuning and integrating the ghosts' movement and individual behaviours. These were investigated through repeated gameplay and corrected iteratively.
- **Difficulty and progression:** Early versions made it too difficult to progress through a level. We used gameplay sessions to identify and adjust the behaviour contributing to that difficulty.
- **System synchronisation:** Movement, ghost states, and visual behaviour needed to remain consistent while each entity retained its own behaviour. Integration testing helped reveal these issues.

### 6.2 Suggested Final Verification

Before submitting or releasing a new build, perform a final pass covering the full game loop, configuration loading, persistent highscores, level progression, game-over handling, and the cheat-mode features. Record the date, build tested, result, and any defects found. These checks should be marked as completed only after they have actually been performed.

## 7. Blocking Points and Conflicts

The project did not follow a completely predefined implementation path. The main blocking points were technical and arose while integrating systems that needed to work together.

### 7.1 Adapting the Ghost House

One of the main challenges was changing the original ghost-house logic. In the original Pac-Man, the ghosts share a home area and follow specific rules around leaving and returning to it. Our design required the ghosts to occupy separate starting positions/corners. This meant that the original assumptions could not be reused unchanged.

### 7.2 Keeping Ghosts Independent but Consistent

Each ghost needed to behave as an individual character while still respecting the same maze and navigation system. Balancing shared movement infrastructure with distinct behaviours required iteration and testing.

### 7.3 Cheat Modes and Integration

Adding cheat modes introduced additional interactions with normal gameplay. These features needed to support evaluation without causing the rest of the game systems to become inconsistent.

### 7.4 Learning Curve

Pygame and the broader process of building a complete game were new areas of work. We therefore learned and implemented progressively, sometimes revisiting earlier decisions when later features exposed limitations.

No specific interpersonal conflict was reported. The main difficulties were technical coordination, integration, and adapting the original mechanics to the project's requirements.

## 8. Retrospective and Lessons Learned

The project reinforced the value of building a complex application in layers. Starting with the original Pac-Man gave us a concrete reference, while integrating the generated maze and node system helped us understand how the game entities depended on a shared structure.

The most challenging work was not simply implementing individual features, but ensuring that movement, ghost states, navigation, visuals, and cheat modes remained consistent when combined.

The Kanban approach suited this process because it allowed us to adapt priorities as we discovered issues. Repeated gameplay testing was essential: several defects only became clear when the complete systems interacted.

For future projects, we would keep the iterative workflow but make progress records more explicit by recording task dates, ownership, test results, and decisions as they happen.

---
