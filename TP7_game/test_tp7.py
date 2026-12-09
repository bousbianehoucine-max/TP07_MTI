"""Tests pytest du TP7: py -m pytest test_tp7.py

Les tests du workshop, du chargeur de niveaux (Reflection) et du tutoriel n'ont pas besoin de pygame.
Le test du plateau (GameBoardTP7) est ignore automatiquement si pygame n'est pas installe.
"""
import contextlib
import io
import json
import os
import random
import tempfile
from types import SimpleNamespace

import pytest

from tp5.singleton import PlayerManager, SingletonMeta
from tp5.worlds import SpaceWorldFactory, FantasyWorldFactory
from tp7.loader import LevelError, LevelLoader, load_class
from tp7.tutorial import DemoRunner, Scenario, Step, TutorialError, load_scenario
from workshop7 import part1_type as w1
from workshop7 import part2_isinstance as w2
from workshop7 import part3_vars_dir as w3
from workshop7 import part4_class_details as w4
from workshop7 import part5_dynamic as w5
from workshop7 import part6_call as w6
from workshop7 import part7_complex as w7


def output_of(function, *args):
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        function(*args)
    return buffer.getvalue()


# ======================================================================
# Workshop 7
# ======================================================================
def test_type_function():
    text = output_of(w1.script_1)
    assert "<class 'int'>" in text and "<class 'float'>" in text
    assert "<class 'bool'>" in text and "<class 'complex'>" in text
    assert "<class 'tuple'>" in output_of(w1.script_2)
    assert "different object types" in output_of(w1.script_3)
    assert "'x': 'Hello'" in output_of(w1.script_4)


def test_calculate_with_integers_and_reals():
    assert w2.calculate(3, 4) == 7
    assert w2.calculate(3, 4.5) == 7.5
    assert w2.calculate(2.5, 4, 'mult') == 10.0
    assert w2.calculate(10, 2.5, 'diff') == 7.5
    with pytest.raises(TypeError):
        w2.calculate_book(3, 4.5)            # la version du livre refuse les reels
    with pytest.raises(TypeError):
        with contextlib.redirect_stdout(io.StringIO()):
            w2.calculate('3', 4)


def test_isinstance_examples():
    text = output_of(w2.demo_isinstance)
    assert "Is int_1 an integer? True" in text
    assert "Is list_1 a list? True" in text
    assert output_of(w2.demo_isinstance_class).split() == ["True", "False", "True"]


def test_vars_and_dir():
    assert vars(w3.Student()) == {'Name': 'Leo', 'Age': 22, 'Course': 'MBA', 'City': 'Mumbai'}
    assert vars(w3.Student("Samir", 22, "MBB", "Bouira"))['City'] == 'Bouira'
    assert dir(w3.Student3()) == [10, 20, 30]             # __dir__ personnalise
    assert 'append' in dir([1, 2, 3]) and 'items' in dir({}) and 'is_integer' in dir(1.5)


def test_class_details():
    assert w4.Data.__bases__ == (object,)
    assert w4.SubData.__bases__ == (w4.Data,)
    assert w4.Data.__doc__ == "Data Class" and w4.SubData.__doc__ == "SubData Class"
    assert 'd_id' in w4.Data.__dict__ and 'd_id' not in w4.SubData.__dict__


def test_dynamic_attributes_init_and_code():
    assert "x" in output_of(w5.demo_attributes)
    assert output_of(w5.demo_init).strip() == "1"
    assert output_of(w5.demo_code).split("\n")[:2] == ["Test old code", "Test new code"]


def test_call_and_callable():
    assert "200" in output_of(w6.demo_call)
    text = output_of(w6.demo_callable)
    assert "Is variable callable?  False" in text
    assert "Is student instance callable?  False" in output_of(w6.demo_student_without_call)
    assert "Hello, I am a student." in output_of(w6.demo_student_with_call)


def test_complex_numbers():
    a, b = w7.ComplexIt(1, 5), w7.ComplexIt(3, 2)
    assert a + b == w7.ComplexIt(4, 7)
    assert a - b == w7.ComplexIt(-2, 3)
    assert a * b == w7.ComplexIt(-7, 17)
    assert a / b == w7.ComplexIt(1, 1)
    assert abs(w7.ComplexIt(3, 4)) == 5
    assert -a == w7.ComplexIt(-1, -5)
    assert a + 4.5 == a + w7.ComplexIt(4.5, 0)
    assert "illegal operation" in output_of(lambda: a <= b)
    with pytest.raises(NotImplementedError):
        a ** 2


# ======================================================================
# Reflection: niveaux et mondes charges depuis des fichiers
# ======================================================================
def make_folder(levels):
    folder = tempfile.mkdtemp()
    for number, data in levels.items():
        with open(os.path.join(folder, f"level_{number}.json"), "w", encoding="utf-8") as f:
            json.dump(data, f)
    return folder


GOOD = {"name": "Test", "world": "tp5.worlds.FantasyWorldFactory",
        "monsters": [{"key": "zombie", "count": 2}, {"key": "normal", "count": 1}]}


def test_load_class_by_name():
    assert load_class("tp5.worlds.SpaceWorldFactory") is SpaceWorldFactory
    with pytest.raises(LevelError):
        load_class("tp5.worlds.Inexistante")
    with pytest.raises(LevelError):
        load_class("module_qui_n_existe_pas.Classe")
    with pytest.raises(LevelError):
        load_class("SansModule")


def test_the_five_level_files_load():
    loader = LevelLoader()
    assert loader.available() == [1, 2, 3, 4, 5]
    for number in loader.available():
        spec = loader.load(number)
        assert spec.queue and spec.world.name in ("Space", "Fantasy")
    assert loader.load(1).world.name == "Space" and loader.load(2).world.name == "Fantasy"
    assert loader.load(5).queue[0] == "boss_golem" and loader.load(5).boss == "boss_golem"


def test_world_object_is_created_from_text():
    spec = LevelLoader(make_folder({1: GOOD})).load(1)
    assert isinstance(spec.world.factory, FantasyWorldFactory)
    assert sorted(spec.queue) == ["normal", "zombie", "zombie"]


def test_adding_a_file_adds_a_level():
    folder = make_folder({1: GOOD})
    loader = LevelLoader(folder)
    assert loader.has(1) and not loader.has(2)
    with open(os.path.join(folder, "level_2.json"), "w", encoding="utf-8") as f:
        json.dump(dict(GOOD, name="New level", world="tp5.worlds.SpaceWorldFactory"), f)
    assert loader.has(2)                              # aucun code modifie
    assert loader.load(2).world.name == "Space"


def test_creator_class_is_created_by_reflection():
    data = {"world": "tp5.worlds.FantasyWorldFactory",
            "monsters": [{"key": "dragon", "count": 2, "creator": "tp5.monsters.DragonCreator"}]}
    spec = LevelLoader(make_folder({1: data})).load(1)
    assert [c.key for c in spec.creators] == ["dragon"] and spec.queue == ["dragon", "dragon"]


def test_overrides_and_shuffle_are_reproducible():
    data = dict(GOOD, hp_mult=1.5, speed_mult=1.2, spawn_interval=40)
    a = LevelLoader(make_folder({1: data}), rng=random.Random(1)).load(1)
    b = LevelLoader(make_folder({1: data}), rng=random.Random(1)).load(1)
    assert a.queue == b.queue
    assert (a.hp_mult, a.speed_mult, a.spawn_interval) == (1.5, 1.2, 40)
    assert LevelLoader(make_folder({1: GOOD})).load(1).hp_mult is None


@pytest.mark.parametrize("bad", [
    {"monsters": [{"key": "robot"}]},                                            # pas de monde
    {"world": "tp5.worlds.SpaceWorldFactory"},                                   # pas de monstres
    {"world": "tp5.worlds.World", "monsters": [{"key": "robot"}]},               # pas une WorldFactory
    {"world": "tp5.worlds.SpaceWorldFactory", "monsters": [{"key": "licorne"}]},  # monstre inconnu
    {"world": "tp5.worlds.SpaceWorldFactory", "monsters": [{"key": "robot"}], "boss": "x"},
    {"world": "tp5.worlds.SpaceWorldFactory", "monsters": []},
    {"world": "tp5.worlds.SpaceWorldFactory",
     "monsters": [{"key": "robot", "creator": "tp5.worlds.SpaceWorldFactory"}]},  # pas un createur
])
def test_invalid_level_files_are_refused(bad):
    with pytest.raises(LevelError):
        LevelLoader(make_folder({1: bad})).load(1)


def test_broken_json_is_refused():
    folder = tempfile.mkdtemp()
    with open(os.path.join(folder, "level_1.json"), "w", encoding="utf-8") as f:
        f.write("{ pas du json")
    with pytest.raises(LevelError):
        LevelLoader(folder).load(1)


# ======================================================================
# Reflection: tutoriel lu dans un fichier
# ======================================================================
class FakeBoard:
    def __init__(self):
        self.player = SimpleNamespace(x=100, y=100, SIZE=40, iframes=0, moving=False,
                                      facing_right=True, stats=SimpleNamespace(speed=5.0))
        self.ally = None
        self.fired = self.ally_fired = self.cycles = self.toggles = 0

    def fire(self):
        self.fired += 1

    def fire_ally(self):
        self.ally_fired += 1

    def cycle_shooting(self, step=1):
        self.cycles += 1

    def toggle_ally(self):
        self.toggles += 1
        self.ally = SimpleNamespace()


def run_all(scenario, board):
    runner, frames = DemoRunner(scenario, board), 0
    while not runner.done:
        runner.tick()
        frames += 1
    return frames


def test_tutorial_file_loads():
    scenario = load_scenario()
    assert scenario.title and len(scenario.steps) >= 5
    assert {s.action for s in scenario.steps} >= {"move", "fire", "cycle_mode", "ally"}


def test_runner_plays_every_frame_of_every_step():
    scenario = load_scenario()
    board = FakeBoard()
    assert run_all(scenario, board) == sum(s.frames for s in scenario.steps)
    assert board.cycles == 1 and board.toggles == 1          # actions "une seule fois"
    assert board.fired > 0 and board.ally_fired > 0
    assert board.player.iframes > 0                          # la demo ne peut pas perdre


def test_move_action_is_clamped_to_the_screen():
    board = FakeBoard()
    scenario = Scenario("t", [Step("left", "move", 500, {"direction": "left"})])
    run_all(scenario, board)
    assert board.player.x == 0 and board.player.facing_right is False


def test_unknown_action_is_refused():
    folder = tempfile.mkdtemp()
    path = os.path.join(folder, "t.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"steps": [{"text": "x", "action": "teleport", "frames": 10}]}, f)
    with pytest.raises(TutorialError):
        load_scenario(path)
    with pytest.raises(TutorialError):
        load_scenario(os.path.join(folder, "absent.json"))


def test_new_action_only_needs_a_method():
    class MyRunner(DemoRunner):
        def do_jump(self):
            self.board.fired += 100
    runner = MyRunner(Scenario("t", [Step("jump", "jump", 2)]), FakeBoard())
    runner.tick()
    assert runner.board.fired == 100


# ======================================================================
# Plateau (necessite pygame)
# ======================================================================
class FakeAudio:
    def play(self, name):
        pass


def test_board_uses_level_files():
    pytest.importorskip("pygame")
    from tp4.progression import PlayerStats
    from tp4.save import SaveData
    from tp7.board import GameBoardTP7
    SingletonMeta._instances.pop(PlayerManager, None)
    data = SaveData()
    stats = PlayerStats(data)
    stats.reset_run()
    board = GameBoardTP7(data, stats, FakeAudio())
    assert board.level_spec is not None and board.world.name == "Space"
    assert len(board.spawn_queue) == board.config.count == 5
    board.level = 6                                           # pas de fichier: niveau du TP6
    board._begin_level()
    assert board.level_spec is None
    SingletonMeta._instances.pop(PlayerManager, None)
