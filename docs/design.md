# Bench Link: Design

## Aim

One of each crafting station is enough for a whole base, wherever in the base you build. The game wants a bench of the right type within range of every piece, so large bases fill up with extra benches.

## How It Works

1. **Links.** Two stations link when they are closer than the larger of their build ranges (plus `LinkSlack`). Links chain into clusters. Distances are flat, like the game's build range.
2. **One of each type.** A station that repeats a type in its cluster is a duplicate: it doesn't link, so extra benches can't carry a cluster further and further. Of two, the stronger one counts, and between equals the one built first.
3. **Building.** Every check for a piece's station goes through `CraftingStation.HaveBuildStationInRange`, so one postfix covers placing, removing and the hammer's menu. The game's answer comes first. The mod only steps in when that finds nothing, or finds a duplicate while the linked one is in range as well.

`Clusters/StationGraph.cs` has the maths without any Unity types, so it can be tested without the game. `StationClusters` builds the graph from the loaded stations when one appears or disappears, and at most once a second otherwise, so that upgrades count.

## What the Player Sees

- **Gold means linked and white means on its own**, for the rings around benches and the areas on the map. The bench you look at has a blue ring while you build.
- **`Shift+E`** on a station lights up its whole cluster, with a marker on each. Only the player who asked sees it.
- **Rings lie on the floor around the bench**, not on the ground below it, where a raised floor would hide them.

## Decisions

- **Nothing is saved.** Links are worked out from the stations that are there.
- **Only loaded stations link**, so in a very large base a cluster can change while you walk. The README says so.
- **Not everyone needs the mod.** `LinkSlack` follows the server if that has it.

## Good to Know

- A bench that is still being placed isn't a station. The game registers its ghost as a real one, which let players remove pieces with no bench nearby. `GhostStations` takes ghosts out again.
- HomeBubble counts the stations a cluster brings into range.
- `benchlink` in the console prints the clusters nearby.
