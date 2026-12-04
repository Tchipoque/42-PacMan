from collections.abc import Iterator
from typing import Any

import pygame

from src.vector import Vector2
from src.constants import (
    BLINKY,
    CHASE,
    CLYDE,
    FREIGHT,
    GHOST,
    INKY,
    NCOLS,
    NROWS,
    ORANGE,
    PINK,
    PINKY,
    RED,
    SCATTER,
    SPAWN,
    TEAL,
    TILEHEIGHT,
    TILEWIDTH,
)
from src.entity import Entity
from src.modes import ModeController
from src.sprites import GhostSprites


class Ghost(Entity):
    sprites: Any

    def __init__(
        self,
        node: Any,
        pacman: Any = None,
        blinky: Any = None,
    ) -> None:
        Entity.__init__(self, node)
        self.name = GHOST
        self.points = 200
        self.goal = Vector2()
        # self.directionMethod = self.goalDirection
        self.pacman = pacman
        self.mode = ModeController(self)
        self.blinky = blinky
        self.homeNode = node
        self.normal_speed = 100

    def update(self, dt: float) -> None:
        self.sprites.update(dt)
        self.mode.update(dt)
        if self.mode.current is SCATTER:
            self.scatter()
        elif self.mode.current is CHASE:
            self.chase()
        elif self.mode.current is SPAWN:
            self.spawn()
        Entity.update(self, dt)

    def reset(self) -> None:
        Entity.reset(self)
        self.points = 200
        self.directionMethod = self.goalDirection

    def scatter(self) -> None:
        self.goal = Vector2()

    def chase(self) -> None:
        self.goal = self.pacman.position

    def startFreight(self) -> None:
        self.mode.setFreightMode()
        if self.mode.current == FREIGHT:
            self.setSpeed(self.normal_speed * 0.5)
            self.directionMethod = self.randomDirection

    def normalMode(self) -> None:
        self.setSpeed(self.normal_speed)
        self.directionMethod = self.goalDirection
        # self.homeNode.denyAccess(DOWN, self)

    def spawn(self) -> None:
        self.goal = self.spawnNode.position

    def setSpawnMode(self) -> None:
        if self.homeNode is not None:
            self.spawnNode = self.homeNode

    def startSpawn(self) -> None:
        self.mode.setSpawnMode()
        if self.mode.current == SPAWN:
            self.setSpeed(150)
            self.directionMethod = self.goalDirection
            self.spawn()

    def setHomeNode(self, node: Any) -> None:
        self.homeNode = node
        self.spawnNode = node

    def setStartNode(self, node: Any) -> None:
        super().setStartNode(node)
        self.homeNode = node
        self.spawnNode = node


class Blinky(Ghost):
    def __init__(
        self,
        node: Any,
        pacman: Any = None,
        blinky: Any = None,
    ) -> None:
        Ghost.__init__(self, node, pacman, blinky)
        self.name = BLINKY
        self.color = RED
        self.sprites = GhostSprites(self)


class Pinky(Ghost):
    def __init__(
        self,
        node: Any,
        pacman: Any = None,
        blinky: Any = None,
    ) -> None:
        Ghost.__init__(self, node, pacman, blinky)
        self.name = PINKY
        self.color = PINK
        self.sprites = GhostSprites(self)

    def scatter(self) -> None:
        self.goal = Vector2(TILEWIDTH * NCOLS, 0)

    def chase(self) -> None:
        self.goal = (
            self.pacman.position
            + self.pacman.directions[self.pacman.direction] * TILEWIDTH * 4
        )


class Inky(Ghost):
    def __init__(
        self,
        node: Any,
        pacman: Any = None,
        blinky: Any = None,
    ) -> None:
        Ghost.__init__(self, node, pacman, blinky)
        self.name = INKY
        self.color = TEAL
        self.sprites = GhostSprites(self)

    def scatter(self) -> None:
        self.goal = Vector2(TILEWIDTH * NCOLS, TILEHEIGHT * NROWS)

    def chase(self) -> None:
        vec1 = (
            self.pacman.position
            + self.pacman.directions[self.pacman.direction] * TILEWIDTH * 2
        )
        vec2 = (vec1 - self.blinky.position) * 2
        self.goal = self.blinky.position + vec2


class Clyde(Ghost):
    def __init__(
        self,
        node: Any,
        pacman: Any = None,
        blinky: Any = None,
    ) -> None:
        Ghost.__init__(self, node, pacman, blinky)
        self.name = CLYDE
        self.color = ORANGE
        self.sprites = GhostSprites(self)

    def scatter(self) -> None:
        self.goal = Vector2(0, TILEHEIGHT * NROWS)

    def chase(self) -> None:
        d = self.pacman.position - self.position
        ds = d.magnitudeSquared()
        if ds <= (TILEWIDTH * 8)**2:
            self.scatter()
        else:
            self.goal = (
                self.pacman.position
                + self.pacman.directions[self.pacman.direction] * TILEWIDTH * 4
            )


class GhostGroup(object):
    def __init__(self, node: Any, pacman: Any) -> None:
        self.blinky = Blinky(node, pacman)
        self.pinky = Pinky(node, pacman)
        self.inky = Inky(node, pacman, self.blinky)
        self.clyde = Clyde(node, pacman)
        self.ghosts: list[Ghost] = [
            self.blinky,
            self.pinky,
            self.inky,
            self.clyde,
        ]

    def __iter__(self) -> Iterator[Ghost]:
        return iter(self.ghosts)

    def update(self, dt: float) -> None:
        for ghost in self:
            ghost.update(dt)

    def startFreight(self) -> None:
        for ghost in self:
            ghost.startFreight()
        self.resetPoints()

    def setSpawnMode(self) -> None:
        for ghost in self:
            ghost.setSpawnMode()

    def updatePoints(self) -> None:
        for ghost in self:
            ghost.points *= 2

    def resetPoints(self) -> None:
        for ghost in self:
            ghost.points = 200

    def reset(self) -> None:
        for ghost in self:
            ghost.reset()

    def hide(self) -> None:
        for ghost in self:
            ghost.visible = False

    def show(self) -> None:
        for ghost in self:
            ghost.visible = True

    def render(self, screen: pygame.Surface) -> None:
        for ghost in self:
            ghost.render(screen)

    def setLevelSpeed(self, level: int) -> None:
        speed = min(100 + (level * 5), 150)

        for ghost in self.ghosts:
            ghost.normal_speed = speed
            ghost.normalMode()
