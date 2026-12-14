[![CI](https://img.shields.io/github/actions/workflow/status/javidahmed64592/valheim-benchlink/ci.yml?branch=main&style=flat-square&label=CI&logo=github)](https://github.com/javidahmed64592/valheim-benchlink/actions/workflows/ci.yml)
[![Package](https://img.shields.io/github/actions/workflow/status/javidahmed64592/valheim-benchlink/package.yml?branch=main&style=flat-square&label=Package&logo=github)](https://github.com/javidahmed64592/valheim-benchlink/actions/workflows/package.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

# BenchLink

Link nearby crafting stations into clusters so one of each bench covers your whole base.
Inside a cluster, every bench's build range counts for every bench type in it.

![Linked Stations](https://github.com/javidahmed64592/Valheim-BenchLink/raw/main/images/linked_stations.png)

## How It Works

Two stations link when they are closer than the larger of their build ranges, and links chain into clusters.
Build anywhere inside the range of **any** station in a cluster to use every station type in it.
A cluster holds **one station of each type**, so extra benches cannot be chained outwards.
With the Hammer out, the rings of nearby benches are shown: gold if linked, white if not.
Rings lie on the floor around a bench, so they show on raised floors and platforms.
Only stations that are loaded around you link, so in a very large base a cluster can change as you move between its far ends.

## Finding Your Benches

Press **Shift+E** on any station to light up every station in its cluster for a few seconds.
Each one gets a marker with its name, upgrade level and distance.

![Cluster Highlight](https://github.com/javidahmed64592/Valheim-BenchLink/raw/main/images/cluster_highlight.png)

## Coverage on the Map

The minimap and the large map show the area each cluster covers: gold for linked clusters, white for stations on their own.

![Coverage Map](https://github.com/javidahmed64592/Valheim-BenchLink/raw/main/images/coverage_map.png)

## Configuration

Settings are in the BepInEx config file `javidahmed64592.benchlink.cfg`.
Settings marked "(Synced with server)" use the server's values when the server has the mod installed.
Changes saved to the file apply straight away, in game or on a server; a server sends its synced settings to every player.
`DisabledFeatures` under `[Debug]` is for testing: it turns parts of the mod off by name. Leave it empty to play normally.

## Compatibility

- Other mods that change crafting station build range, or which station a piece needs, may conflict with how clusters extend the range.
- [HomeBubble](https://thunderstore.io/c/valheim/p/Aestelwen/HomeBubble/) counts stations that a cluster brings into range.
- If a game update breaks part of the mod, that part turns off on its own and the log says which one; the rest keeps working.
- This mod has not been tested with a gamepad, only with keyboard and mouse.

## Uninstalling

Nothing is saved to your world or character, so the mod can be removed at any time.
Pieces already built stay where they are, but you can only build, repair or remove them again within vanilla range of the right station.

## License

This project is licensed under the MIT License - see the [LICENSE](https://github.com/javidahmed64592/Valheim-BenchLink/blob/main/LICENSE) file for details.
