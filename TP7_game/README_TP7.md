# TP7 - Meta programmation : Reflection (type, isinstance, vars, dir, __call__, setattr...)

Lancer le jeu : `py game_tp7.py`   (Python 3 + `pip install pygame`)
Tests : `py -m pip install pytest` puis `py -m pytest test_tp7.py`

`tp4/`, `tp5/` et `tp6/` sont necessaires au jeu et ne sont PAS modifies (+ `game_oop.py`, `homework_monsters.py`).
Tout le TP7 est dans `tp7/` (le plateau du TP6 est etendu) et `workshop7/`.

## Workshop (livre p.92-98)
| Fichier | Contenu |
|---|---|
| `workshop7/part1_type.py` | fonction `type()` : types de base, comparaison, creation dynamique d'un type + `vars()` |
| `workshop7/part2_isinstance.py` | `calculate` du livre, `calculate` amelioree (entiers et reels), `isinstance()` |
| `workshop7/part3_vars_dir.py` | `vars()` (Student), `dir()` (module, list, dict, float, sans parametre, classe, `__dir__` personnalise) |
| `workshop7/part4_class_details.py` | `__class__`, `__bases__`, `__dict__`, `__doc__` (Data / SubData) |
| `workshop7/part5_dynamic.py` | ajout dynamique d'attributs, `setattr(A, '__init__', init)`, modification de `__code__` |
| `workshop7/part6_call.py` | `__call__()` et `callable()` |
| `workshop7/part7_complex.py` | classe `ComplexIt` (operateurs `__add__`, `__sub__`, `__mul__`...) |

Chaque fichier se lance seul : `py workshop7/part1_type.py`

Le livre contient quelques erreurs, corrigees dans le code (commentees dans les fichiers) :
`list_1` non defini (part2), `__init__` qui retourne `self.x` et `Student()` sans argument (part3),
`sqrt` non importe (part7).

## Homework W7 Reflection (page 134-135)
| Exigence | Fichier |
|---|---|
| Charger les niveaux et les mondes depuis un fichier | `tp7/loader.py` + `tp7/levels/level_<N>.json` |
| Ajouter de nouveaux niveaux avec un fichier, sans modifier le code | un nouveau `tp7/levels/level_<N>.json` |
| Tutoriel interactif lu dans un fichier et execute comme une Demo | `tp7/tutorial.py` + `tp7/tutorial.json` |

Integration au jeu (`tp7/board.py`, `tp7/app.py`) :
- Au debut de chaque niveau, si `level_<N>.json` existe, `LevelLoader` lit le fichier et cree par
  **reflection** (`importlib` + `getattr`) le monde (ex. `"tp5.worlds.SpaceWorldFactory"`) et, si besoin,
  les createurs de monstres. Sinon, c'est le niveau du TP6 (niveaux illimites).
- Un fichier invalide ne casse pas le jeu : message dans la console, puis niveau par defaut.
- Au premier "New game", `tutorial.json` est lu et joue comme une demo (le joueur se deplace, tire,
  change de mode de tir, recrute un allie). `ENTER` ou `ESC` passe la demo.

Format d'un niveau :
```json
{"name": "Space Arrival", "world": "tp5.worlds.SpaceWorldFactory",
 "monsters": [{"key": "robot", "count": 3}, {"key": "fast", "count": 2}],
 "boss": "boss_golem", "hp_mult": 1.0, "speed_mult": 1.0, "spawn_interval": 60}
```
(`boss`, `hp_mult`, `speed_mult`, `spawn_interval` sont optionnels ; un monstre peut avoir
`"creator": "module.ClasseCreator"`.)

Ajouter un niveau : creer `tp7/levels/level_6.json`. Ajouter une etape au tutoriel : une ligne dans
`tp7/tutorial.json` ; une nouvelle action = une methode `do_<action>` dans `DemoRunner`.
