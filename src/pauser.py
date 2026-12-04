from collections.abc import Callable


class Pause():
    def __init__(self, paused: bool = False) -> None:
        self.paused = paused
        self.timer = 0.0
        self.pauseTime: float | None = None
        self.func: Callable[[], None] | None = None

    def update(self, dt: float) -> Callable[[], None] | None:
        if self.pauseTime is not None:
            self.timer += dt
            if self.timer >= self.pauseTime:
                self.timer = 0
                self.paused = False
                self.pauseTime = None
                return self.func
        return None

    def setPause(
        self,
        playerPaused: bool = False,
        pauseTime: float | None = None,
        func: Callable[[], None] | None = None,
    ) -> None:
        self.timer = 0
        self.func = func
        self.pauseTime = pauseTime
        self.flip()

    def flip(self) -> None:
        self.paused = not self.paused
