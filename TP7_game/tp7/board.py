"""GameBoardTP7: GameBoardTP6 + niveaux et mondes charges depuis des fichiers (Reflection).

Ce qui change par rapport au TP6 (rien d'autre n'est modifie) :
  - au debut de chaque niveau, si le fichier tp7/levels/level_<N>.json existe, le monde et les
    monstres du niveau viennent du fichier (le LevelLoader cree les objets par reflection) ;
  - sinon, le niveau est celui du TP6 (les niveaux restent illimites).
"""
from dataclasses import replace

from tp6.board import GameBoardTP6
from tp7.loader import LevelError, LevelLoader


class GameBoardTP7(GameBoardTP6):
    def __init__(self, data, stats, audio, resume=False, loader=None):
        # a creer avant super(): reset() -> _begin_level() les utilise
        self.loader = loader or LevelLoader()
        self.level_spec = None
        self.level_creators = []
        super().__init__(data, stats, audio, resume)

    def _begin_level(self):
        super()._begin_level()                      # niveau du TP6 (valeur par defaut)
        self.level_spec, self.level_creators = None, []
        if not self.loader.has(self.level):
            return
        try:
            spec = self.loader.load(self.level)
        except LevelError as err:
            print(f"[level {self.level}] {err} -> niveau par defaut")
            return
        self.level_spec = spec
        self.world = spec.world
        self.spawn_queue = list(spec.queue)
        self.level_creators = list(spec.creators)
        changes = {"count": len(spec.queue), "boss": spec.boss}
        for name in ("hp_mult", "speed_mult", "spawn_interval"):
            if getattr(spec, name) is not None:
                changes[name] = getattr(spec, name)
        self.config = replace(self.config, **changes)

    def _spawn(self):
        if self.level_creators:                     # createurs de monstres venant du fichier
            for creator in self.level_creators:
                self.factory.register(creator)
            self.level_creators = []
        super()._spawn()
