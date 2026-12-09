"""REFLECTION: charger les niveaux et les mondes depuis des fichiers (devoir W7, exigences 1 et 2).

Un niveau = un fichier JSON  tp7/levels/level_<N>.json  :

    {
      "name": "Space Arrival",
      "world": "tp5.worlds.SpaceWorldFactory",                  <- nom de classe (texte)
      "monsters": [{"key": "robot", "count": 3},
                   {"key": "dragon", "count": 2, "creator": "tp5.monsters.DragonCreator"}],
      "boss": "boss_golem",                                      <- optionnel
      "hp_mult": 1.0, "speed_mult": 1.0, "spawn_interval": 60    <- optionnels
    }

Le jeu ne connait pas les classes a l'avance : il lit le TEXTE du fichier, retrouve la classe avec
importlib + getattr (reflection), verifie son type avec issubclass(), puis cree l'objet.
Ajouter un niveau = ajouter un fichier level_<N>.json, sans modifier le code du jeu.

Ce module n'utilise pas pygame (testable sans fenetre).
"""
import importlib
import json
import os
import random
import re
from dataclasses import dataclass, field

from tp4.enemies import ENEMY_SPECS
from tp5.monsters import DEFAULT_CREATORS, MonsterCreator
from tp5.worlds import World, WorldFactory

LEVELS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "levels")
_FILE = re.compile(r"^level_(\d+)\.json$")


class LevelError(ValueError):
    """Fichier de niveau invalide."""


def load_class(path):
    """'tp5.worlds.SpaceWorldFactory' -> la classe SpaceWorldFactory (reflection)."""
    module_name, _, class_name = path.rpartition(".")
    if not module_name:
        raise LevelError(f"nom de classe invalide: '{path}' (attendu: module.Classe)")
    try:
        module = importlib.import_module(module_name)
        return getattr(module, class_name)
    except (ImportError, AttributeError) as err:
        raise LevelError(f"classe introuvable: '{path}' ({err})")


@dataclass
class LevelSpec:
    number: int
    name: str
    world: World
    queue: list                       # cles des monstres, dans l'ordre d'apparition (boss en premier)
    boss: str = None
    hp_mult: float = None             # None = valeur par defaut du jeu
    speed_mult: float = None
    spawn_interval: int = None
    creators: list = field(default_factory=list)   # createurs de monstres crees par reflection


class LevelLoader:
    def __init__(self, folder=LEVELS_DIR, rng=None):
        self.folder = folder
        self._rng = rng or random

    # ---- quels niveaux existent ? (un fichier = un niveau) ----
    def available(self):
        if not os.path.isdir(self.folder):
            return []
        found = [int(m.group(1)) for name in os.listdir(self.folder)
                 if (m := _FILE.match(name))]
        return sorted(found)

    def has(self, number):
        return number in self.available()

    # ---- lecture ----
    def load(self, number):
        path = os.path.join(self.folder, f"level_{number}.json")
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, json.JSONDecodeError) as err:
            raise LevelError(f"level_{number}.json illisible: {err}")
        return self.build(number, data)

    def build(self, number, data):
        """Cree les objets decrits par le dictionnaire `data`."""
        if not isinstance(data, dict):
            raise LevelError("le fichier doit contenir un objet JSON")
        for key in ("world", "monsters"):
            if key not in data:
                raise LevelError(f"champ obligatoire manquant: '{key}'")

        # --- le monde: nom de classe -> classe -> objet ---
        world_cls = load_class(data["world"])
        if not (isinstance(world_cls, type) and issubclass(world_cls, WorldFactory)):
            raise LevelError(f"'{data['world']}' n'est pas une WorldFactory")
        world = World(world_cls())

        # --- les monstres ---
        known = set(ENEMY_SPECS) | {c.key for c in DEFAULT_CREATORS}
        queue, creators = [], []
        for entry in data["monsters"]:
            key, count = entry.get("key"), int(entry.get("count", 1))
            if "creator" in entry:
                creator_cls = load_class(entry["creator"])
                if not (isinstance(creator_cls, type) and issubclass(creator_cls, MonsterCreator)):
                    raise LevelError(f"'{entry['creator']}' n'est pas un MonsterCreator")
                creator = creator_cls()
                creators.append(creator)
                key = key or creator.key
                known.add(creator.key)
            if key not in known:
                raise LevelError(f"monstre inconnu: '{key}'")
            queue += [key] * count
        if not queue:
            raise LevelError("le niveau n'a aucun monstre")
        self._rng.shuffle(queue)

        boss = data.get("boss")
        if boss:
            if boss not in ENEMY_SPECS:
                raise LevelError(f"boss inconnu: '{boss}'")
            queue.insert(0, boss)

        return LevelSpec(number=number, name=data.get("name", f"Level {number}"), world=world,
                         queue=queue, boss=boss, hp_mult=data.get("hp_mult"),
                         speed_mult=data.get("speed_mult"),
                         spawn_interval=data.get("spawn_interval"), creators=creators)
