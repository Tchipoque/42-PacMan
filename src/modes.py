from typing import Any
from typing import cast

from src.constants import CHASE, FREIGHT, SCATTER, SPAWN


class MainMode(object):
    """Track the alternating scatter and chase schedule."""

    def __init__(self) -> None:
        self.timer: float = 0
        self.chase()
        self.time: float

    def update(self, dt: float) -> None:
        self.timer += dt
        if self.timer >= self.time:
            if self.mode is SCATTER:
                self.chase()
            elif self.mode is CHASE:
                self.scatter()

    def scatter(self) -> None:
        self.mode = SCATTER
        self.time = 7
        self.timer = 0

    def chase(self) -> None:
        self.mode = CHASE
        self.time = 20
        self.timer = 0


class ModeController(object):
    """Coordinate normal ghost modes with freight and spawn modes."""

    def __init__(self, entity: Any) -> None:
        self.timer: float = 0
        self.time: float | None = None
        self.mainmode = MainMode()
        self.current = self.mainmode.mode
        self.entity = entity

    def update(self, dt: float) -> None:
        self.mainmode.update(dt)

        if self.current is FREIGHT:
            self.timer += dt
            if self.timer >= cast(float, self.time):
                self.time = None
                self.timer = 0
                self.entity.normalMode()
                self.current = self.mainmode.mode

        elif self.current is SPAWN:
            # keep counting the leftover freight time while heading home
            if self.time is not None:
                self.timer += dt
            atHome = self.entity.node == self.entity.spawnNode
            expired = self.time is None or self.timer >= self.time
            if atHome and expired:
                self.time = None
                self.timer = 0
                self.entity.normalMode()
                self.current = self.mainmode.mode

        else:   # SCATTER / CHASE
            self.current = self.mainmode.mode

    def setSpawnMode(self) -> None:
        if self.current is FREIGHT:
            # keep self.timer and self.time so the remaining freight
            # time keeps running while the eyes travel home
            self.current = SPAWN

    def setFreightMode(self) -> None:
        if self.current in [SCATTER, CHASE]:
            self.timer = 0
            self.time = 7
            self.current = FREIGHT
        elif self.current is FREIGHT:
            # Eating another power pellet refreshes the freight window.
            self.timer = 0
