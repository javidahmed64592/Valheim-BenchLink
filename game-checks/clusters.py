"""Stations that link into a cluster and share their build range.

    devharness --profile Dev check game-checks/clusters.py --use bin/Release/BenchLink.dll
"""

import math
import time

from valheim_devharness.game import plain

MODS = ["BenchLink"]

# Flat, open ground in the test world.
SITE = (-283, 283)
LEFTOVERS = ("piece_workbench", "forge", "woodiron_pole", "piece_bed02")
# Within the workbench's build range of 20 m, but well outside the forge's.
FORGE_AWAY = 16
BUILDER_AWAY = 12
# From further than 2 m a station says "Too far".
NEAR = 0.9


def before_each(game):
    """Start at noon on open ground, unnoticed, with a linked workbench and forge west of the character."""
    game.console("tod 0.5")
    game.console("env Clear")
    game.cheat("god", True)
    game.cheat("ghost", True)
    if not game.state()["takesInput"]:
        game.press("Escape")
    game.wait_until(lambda: game.state()["takesInput"], "the windows to close")
    if math.dist(game.state()["position"][::2], SITE) > 50:
        game.console(f"goto {SITE[0]} {SITE[1]}")
        game.wait_until(lambda: arrived(game), "the character to arrive", timeout=60)
        # The ground takes a moment to load around it.
        time.sleep(5)
    for prefab in LEFTOVERS:
        for left in game.find(prefab, radius=60):
            game.remove(left)
    game.move([SITE[0], 600, SITE[1]])
    x, y, z = game.state()["position"]
    game.spawn("piece_workbench", position=[x + BUILDER_AWAY, height(game, x + BUILDER_AWAY, z), z])
    far = x + BUILDER_AWAY + FORGE_AWAY
    game.spawn("forge", position=[far, height(game, far, z), z])
    game.move([x, y + 1, z])
    time.sleep(1)


def arrived(game):
    """Whether the character is standing still at the site, after the teleport."""
    before = game.state()["position"]
    time.sleep(0.5)
    after = game.state()["position"]
    return math.dist(after[::2], SITE) < 5 and math.dist(before, after) < 0.01 and after[1] > 31


def height(game, x, z):
    """The height of the ground at a point, found by standing there."""
    game.move([x, 600, z])
    return game.state()["position"][1]


def texts(game):
    """The texts on the screen."""
    return [plain(text["text"]) for text in game.windows()["texts"]]


def check_shift_e_shows_the_cluster(game):
    """Shift+E on the workbench lights up both stations, with a marker on each."""
    game.stand_by(game.find("piece_workbench", radius=60)[0], distance=NEAR)
    since = game.now()
    game.press("Shift+E")
    game.wait_for_message("Showing 2 linked stations", since)
    game.look_at(game.find("forge", radius=60)[0])
    game.wait_until(lambda: any(text.startswith("Forge\n") for text in texts(game)), "a marker on the forge")


def check_a_station_out_of_reach_does_not_link(game):
    """A workbench alone, with the forge gone, says that it isn't linked."""
    game.remove(game.find("forge", radius=60)[0])
    time.sleep(1)
    game.stand_by(game.find("piece_workbench", radius=60)[0], distance=NEAR)
    since = game.now()
    game.press("Shift+E")
    game.wait_for_message("is not linked to any other station", since)


def check_building_with_the_range_of_another_station(game):
    """A forge's piece can be built near the workbench, outside the forge's own range."""
    learn(game)
    site = game.state()["position"]
    forge = game.find("forge", radius=60)[0]
    game.expect(forge["distance"] > 24, f"the forge to be out of its own range; it's {forge['distance']:.0f} m away")
    game.select("woodiron_pole")
    game.look_at([site[0] - 2, site[1], site[2]])
    time.sleep(0.5)
    game.controls.click("left")
    game.wait_until(lambda: game.find("woodiron_pole", radius=10), "the iron pole to be built")


def learn(game):
    """Have the hammer in hand, with the materials and both stations known, as after using them."""
    x, z = SITE
    if not any(item["prefab"] == "Hammer" for item in game.state()["inventory"]):
        for station in ("piece_workbench", "forge"):
            game.console("nocost on")
            game.stand_by(game.find(station, radius=60)[0], distance=NEAR)
            game.press("E")
            game.wait_until(lambda: not game.state()["takesInput"], "the station to open")
            game.press("Escape")
            game.wait_until(lambda: game.state()["takesInput"], "the station to close")
        game.console("nocost off")
        game.give("Wood", count=20)
        game.give("Iron", count=20)
        game.give("Hammer", equip=True)
        time.sleep(1)
    game.move([x, 600, z])
    game.wait_until(lambda: game.state()["piece"], "the hammer to be in hand")
