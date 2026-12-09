"""REFLECTION: un tutoriel interactif lu dans un fichier et execute comme une Demo (devoir W7, exigence 3).

Le scenario est dans tp7/tutorial.json :

    {"title": "How to play",
     "steps": [{"text": "Move with W A S D", "action": "move", "args": {"direction": "right"}, "frames": 60}, ...]}

Chaque etape donne un texte (affiche a l'ecran), une action et une duree en images. L'action est
un NOM (texte) : le DemoRunner retrouve la methode  do_<action>  avec getattr (reflection) et
l'execute sur le plateau a chaque image. Ajouter une action = ajouter une methode do_xxx.

Ce module n'utilise pas pygame (testable sans fenetre).
"""
import json
import os
from dataclasses import dataclass, field

from tp4.settings import HEIGHT, WIDTH

TUTORIAL_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tutorial.json")

DIRECTIONS = {"left": (-1, 0), "right": (1, 0), "up": (0, -1), "down": (0, 1)}


class TutorialError(ValueError):
    """Fichier de tutoriel invalide."""


@dataclass
class Step:
    text: str
    action: str
    frames: int
    args: dict = field(default_factory=dict)


@dataclass
class Scenario:
    title: str
    steps: list


def load_scenario(path=TUTORIAL_FILE):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as err:
        raise TutorialError(f"tutoriel illisible: {err}")
    steps = []
    for i, raw in enumerate(data.get("steps", []), start=1):
        action = raw.get("action", "")
        if not hasattr(DemoRunner, "do_" + action):          # reflection: l'action existe-t-elle ?
            raise TutorialError(f"etape {i}: action inconnue '{action}'")
        frames = int(raw.get("frames", 0))
        if frames <= 0 or not raw.get("text"):
            raise TutorialError(f"etape {i}: 'text' et 'frames' (> 0) sont obligatoires")
        steps.append(Step(raw["text"], action, frames, dict(raw.get("args", {}))))
    if not steps:
        raise TutorialError("le tutoriel n'a aucune etape")
    return Scenario(data.get("title", "Tutorial"), steps)


class DemoRunner:
    """Execute le scenario sur un plateau, image par image."""

    def __init__(self, scenario, board):
        self.scenario, self.board = scenario, board
        self.index = 0          # etape en cours
        self.frame = 0          # image dans l'etape

    @property
    def done(self):
        return self.index >= len(self.scenario.steps)

    @property
    def step(self):
        return None if self.done else self.scenario.steps[self.index]

    @property
    def first(self):
        return self.frame == 0

    def tick(self):
        if self.done:
            return
        step = self.step
        self.board.player.iframes = max(self.board.player.iframes, 5)    # la demo ne peut pas perdre
        getattr(self, "do_" + step.action)(**step.args)                  # REFLECTION
        self.frame += 1
        if self.frame >= step.frames:
            self.index += 1
            self.frame = 0

    # ---- les actions (une methode do_<nom> par action du fichier) ----
    def do_wait(self):
        pass

    def do_move(self, direction="right"):
        dx, dy = DIRECTIONS[direction]
        p = self.board.player
        speed = p.stats.speed
        p.x = max(0, min(WIDTH - p.SIZE, p.x + dx * speed))
        p.y = max(0, min(HEIGHT - p.SIZE, p.y + dy * speed))
        p.moving = True
        if dx:
            p.facing_right = dx > 0

    def do_fire(self):
        self.board.fire()

    def do_cycle_mode(self, fire=False):
        if self.first:
            self.board.cycle_shooting(1)
        if fire:
            self.board.fire()

    def do_ally(self):
        if self.first:
            self.board.toggle_ally()
        if self.board.ally is not None:
            self.board.fire_ally()
