import pygame
# import pygame.font
from typing import Any

from src.vector import Vector2
from src.constants import (
    GAMEOVERTXT,
    LEVELTXT,
    PAUSETXT,
    READYTXT,
    SCORETXT,
    TILEHEIGHT,
    TILEWIDTH,
    TIMERTXT,
    WHITE,
    YELLOW,
)


class Text():
    def __init__(
        self,
        text: str,
        color: Any,
        x: float,
        y: float,
        size: int,
        time: float | None = None,
        id: int | None = None,
        visible: bool = True,
    ) -> None:
        self.id = id
        self.text = text
        self.color = color
        self.size = size
        self.visible = visible
        self.position = Vector2(x, y)
        self.timer: float = 0
        self.lifespan = time
        self.label: Any = None
        self.destroy = False
        self.setupFont("assets/PressStart2P-Regular.ttf")
        self.createLabel()

    def setupFont(self, fontpath: str) -> None:
        self.font = pygame.font.Font(fontpath, self.size)

    def createLabel(self) -> None:
        self.label = self.font.render(self.text, True, self.color)

    def setText(self, newtext: Any) -> None:
        self.text = str(newtext)
        self.createLabel()

    def update(self, dt: float) -> None:
        if self.lifespan is not None:
            self.timer += dt
            if self.timer >= self.lifespan:
                self.timer = 0
                self.lifespan = None
                self.destroy = True

    def render(self, screen: pygame.Surface) -> None:
        if self.visible:
            x, y = self.position.asTuple()
            screen.blit(self.label, (x, y))


class TextGroup():
    def __init__(self) -> None:
        self.nextid = 10
        self.alltext: dict[int, Text] = {}
        self.setupText()
        self.showText(READYTXT)

    def addText(
        self,
        text: str,
        color: Any,
        x: float,
        y: float,
        size: int,
        time: float | None = None,
        id: int | None = None,
    ) -> int:
        self.nextid += 1
        self.alltext[self.nextid] = Text(
            text, color, x, y, size, time=time, id=id
        )
        return self.nextid

    def removeText(self, id: int) -> None:
        self.alltext.pop(id)

    def setupText(self) -> None:
        size = TILEHEIGHT - 10

        self.alltext[SCORETXT] = Text(
            "0".zfill(8), WHITE, 0, TILEHEIGHT, size
        )
        self.alltext[LEVELTXT] = Text(
            str(1).zfill(3), WHITE, 16 * TILEWIDTH, TILEHEIGHT, size
        )
        self.alltext[TIMERTXT] = Text(
            "120", WHITE, 8 * TILEWIDTH, TILEHEIGHT, size
        )

        mid_y = TILEHEIGHT * 13

        self.alltext[READYTXT] = Text(
            "READY!", YELLOW, 8.25 * TILEWIDTH, mid_y, size,
            visible=False
        )
        self.alltext[PAUSETXT] = Text(
            "PAUSED!", YELLOW, 7.625 * TILEWIDTH, mid_y, size,
            visible=False
        )
        self.alltext[GAMEOVERTXT] = Text(
            "GAMEOVER!", YELLOW, 7 * TILEWIDTH, mid_y, size,
            visible=False
        )

        self.addText("SCORE", WHITE, 0, 0, size)
        self.addText("TIME", WHITE, 8 * TILEWIDTH, 0, size)
        self.addText("LEVEL", WHITE, 15 * TILEWIDTH, 0, size)

    def update(self, dt: float) -> None:
        for tkey in list(self.alltext.keys()):
            self.alltext[tkey].update(dt)
            if self.alltext[tkey].destroy:
                self.removeText(tkey)

    def showText(self, id: int) -> None:
        self.hideText()
        self.alltext[id].visible = True

    def hideText(self) -> None:
        self.alltext[READYTXT].visible = False
        self.alltext[PAUSETXT].visible = False
        self.alltext[GAMEOVERTXT].visible = False

    def updateScore(self, score: int) -> None:
        self.updateText(SCORETXT, str(score).zfill(8))

    def updateLevel(self, level: int) -> None:
        self.updateText(LEVELTXT, str(level + 1).zfill(3))

    def updateTimer(self, time_left: float) -> None:
        self.updateText(TIMERTXT, str(int(time_left)).zfill(3))

    def updateText(self, id: int, value: str) -> None:
        if id in self.alltext.keys():
            self.alltext[id].setText(value)

    def render(self, screen: pygame.Surface) -> None:
        for tkey in list(self.alltext.keys()):
            self.alltext[tkey].render(screen)
