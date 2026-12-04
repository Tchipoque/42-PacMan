import pygame
from pygame.locals import K_DOWN, K_LEFT, K_RIGHT, K_UP
from typing import Any

from src.vector import Vector2
from src.constants import (
    DOWN,
    LEFT,
    PACMAN,
    PORTAL,
    RIGHT,
    STOP,
    TILEWIDTH,
    UP,
    YELLOW,
)
from src.entity import Entity
from src.sprites import PacmanSprites


class Pacman(Entity):
    def __init__(self, node: Any) -> None:
        Entity.__init__(self, node)
        self.name = PACMAN
        self.directions = {
            STOP: Vector2(),
            UP: Vector2(0, -1),
            DOWN: Vector2(0, 1),
            LEFT: Vector2(-1, 0),
            RIGHT: Vector2(1, 0)
        }
        self.direction = STOP
        self.speed: float = 100 * TILEWIDTH / 16
        self.normal_speed = self.speed
        self.radius = 10
        self.color = YELLOW
        self.direction = LEFT
        self.setBetweenNodes(LEFT)
        self.node = node
        self.setPosition()
        self.target = node
        self.collideRadius = 5
        self.alive = True
        self.sprites = PacmanSprites(self)

    def setPosition(self) -> None:
        self.position = self.node.position.copy()

    def reset(self) -> None:
        Entity.reset(self)
        self.speed = self.normal_speed
        self.direction = LEFT
        self.setBetweenNodes(LEFT)
        self.alive = True
        self.image = self.sprites.getStartImage()
        self.sprites.reset()

    def die(self) -> None:
        self.alive = False
        self.direction = STOP

    def update(self, dt: float) -> None:
        self.sprites.update(dt)
        self.position += self.directions[self.direction] * self.speed * dt
        direction = self.getValidKey()

        if self.overshotTarget():
            self.node = self.target

            if self.node.neighbors[PORTAL] is not None:
                self.node = self.node.neighbors[PORTAL]

            self.target = self.getNewTarget(direction)

            if self.target is not self.node:
                self.direction = direction
            else:
                self.target = self.getNewTarget(self.direction)

            if self.target is self.node:
                self.direction = STOP

            self.setPosition()

        else:
            if self.oppositeDirection(direction):
                self.reverseDirection()

    def validDirection(self, direction: int) -> bool:
        if direction is not STOP:
            if self.node.neighbors[direction] is not None:
                return True
        return False

    def getNewTarget(self, direction: int) -> Any:
        if self.validDirection(direction):
            return self.node.neighbors[direction]
        return self.node

    def getValidKey(self) -> int:
        key_pressed = pygame.key.get_pressed()

        if key_pressed[K_UP]:
            return UP
        if key_pressed[K_DOWN]:
            return DOWN
        if key_pressed[K_LEFT]:
            return LEFT
        if key_pressed[K_RIGHT]:
            return RIGHT

        return STOP

    def overshotTarget(self) -> bool:
        if self.target is not None:
            vec1 = self.target.position - self.node.position
            vec2 = self.position - self.node.position
            node2Target = vec1.magnitudeSquared()
            node2Self = vec2.magnitudeSquared()
            return bool(node2Self >= node2Target)

        return False

    def reverseDirection(self) -> None:
        self.direction *= -1
        temp = self.node
        self.node = self.target
        self.target = temp

    def oppositeDirection(self, direction: int) -> bool:
        if direction is not STOP:
            if direction == self.direction * -1:
                return True
        return False

    def eatPellets(self, pelletList: list[Any]) -> Any:
        for pellet in pelletList:
            if self.collideCheck(pellet):
                return pellet
        return None

    def collideGhost(self, ghost: Any) -> bool:
        return self.collideCheck(ghost)

    def collideCheck(self, other: Any) -> bool:
        d = self.position - other.position
        dSquared = d.magnitudeSquared()
        rSquared: float = (self.collideRadius + other.collideRadius) ** 2

        if bool(dSquared <= rSquared):
            return True

        return False
