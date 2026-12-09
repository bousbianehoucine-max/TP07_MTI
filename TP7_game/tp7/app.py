"""AppTP7: meme application que le TP6 + le tutoriel (Demo) lu dans tp7/tutorial.json au demarrage."""
import copy

import pygame

from tp4.progression import PlayerStats
from tp4.screens import Screen, draw_text
from tp4.settings import HEIGHT, WIDTH
from tp6.app import AppTP6, GameScreenTP6
from tp7.board import GameBoardTP7
from tp7.tutorial import DemoRunner, TutorialError, load_scenario


class TutorialScreen(Screen):
    """Joue le scenario du fichier sur un plateau de demonstration, puis lance la vraie partie."""

    def __init__(self, app, scenario):
        super().__init__(app)
        self.scenario = scenario
        data = copy.deepcopy(app.data)                  # la demo ne touche pas a la sauvegarde
        stats = PlayerStats(data)
        stats.reset_run()
        self.board = GameBoardTP7(data, stats, app.audio)
        self.runner = DemoRunner(scenario, self.board)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER,
                                                         pygame.K_ESCAPE):
            self.app.begin_game()

    def update(self):
        self.runner.tick()
        self.board.update()
        if self.runner.done:
            self.app.begin_game()

    def draw(self, surface):
        r = self.app.renderer
        r.fps = self.app.clock.get_fps()
        r.show_fps = False
        r.draw(surface, self.board, animate=True)
        step = self.runner.step
        if step is None:
            return
        panel = pygame.Surface((WIDTH, 90), pygame.SRCALPHA)
        panel.fill((0, 0, 0, 190))
        surface.blit(panel, (0, HEIGHT - 90))
        fonts = self.app.fonts
        n, total = self.runner.index + 1, len(self.scenario.steps)
        draw_text(surface, f"{self.scenario.title}  ({n}/{total})", fonts["small"], (255, 215, 0),
                  (WIDTH // 2, HEIGHT - 68))
        draw_text(surface, step.text, fonts["small"], (255, 255, 255), (WIDTH // 2, HEIGHT - 40))
        draw_text(surface, "ENTER: skip", fonts["tiny"], (170, 170, 190), (WIDTH - 12, HEIGHT - 14),
                  "right")


class AppTP7(AppTP6):
    def __init__(self):
        super().__init__()
        pygame.display.set_caption("2D Shooting Game - TP7 (Reflection)")
        self.tutorial_seen = False
        try:
            self.scenario = load_scenario()             # lu dans le fichier au demarrage
        except TutorialError as err:
            print(f"[tutorial] {err}")
            self.scenario = None

    def start_new_game(self):
        if self.scenario and not self.tutorial_seen:    # la demo est montree une fois par lancement
            self.tutorial_seen = True
            self.reset_stack(TutorialScreen(self, self.scenario))
        else:
            self.begin_game()

    def begin_game(self):
        stats = PlayerStats(self.data)
        stats.reset_run()
        self.reset_stack(GameScreenTP6(self, GameBoardTP7(self.data, stats, self.audio)))

    def continue_game(self):
        if self.data.has_run:
            stats = PlayerStats(self.data)
            self.reset_stack(GameScreenTP6(self, GameBoardTP7(self.data, stats, self.audio,
                                                             resume=True)))
