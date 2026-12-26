# Hextlers community factions

A player browses six illustrated factions, picks a banner and sees the same style on their board. The army changes its appearance when its owner changes. This cosmetic extension has no gameplay policy. The [game](https://github.com/sneat-games/hextlers) pins reviewed releases separately.

## Delivery plan

1. Review the [contribution contract](spec/features/factions/README.md) independently before drawing the six starter sets.
2. Create and validate the catalogue with negative examples, test adding a seventh set and document the contributor workflow.
3. In the host, verify the upstream pin, choose one faction per seat, render scoped geometry and inspect mobile, desktop, ownership and capture. This repository does not run a website.

AGPL-3.0-only. No third-party artwork or trademark rights are granted.

## Contribute a set

1. Copy the shape of [Highvale](factions/highvale/set.json) into a new directory matching your lowercase ID. Keep the four slot names. Replace every drawing with original art and supply your own title, lore, credit and provenance. No tracing, franchise marks or third-party assets. The host draws the metropolis crown.
2. Use schema 1. Each layer is a pair of a palette token and one closed polygon in a 64 by 64 square. M starts the path, L draws a line, Z closes it. Use 3 to 32 points. Keep the silhouette legible at 32 pixels. The palette uses ink for outlines, snow and mist for highlights, rust, pine and gold for detail and accent for the current player. The [validator](check.py) defines all limits and the fixed starter order. Extra sets follow in ID order.
3. Run `python3 -B check.py`, `python3 -B test.py` and `specscore spec lint --severity warning` with Python 3.10 or later and Specs Core CLI 0.68.1. Open a pull request with previews at small and large sizes. Sign off that you created the art, can contribute it under AGPL-3.0-only and have described any tools used.
4. A maintainer checks provenance, rights, near duplicates, visibility and CI before merge. Review validator changes separately from art. The tests reject exact repeated geometry. They cannot detect every equivalent drawing. CI uses read-only permissions. Host publication requires a second review and pin. No account data or remote content belongs in a set.

## Initial review

[Opus plan review](https://github.com/sneat-games/hextlers-ext-factions/commit/9a5547fcf8149f03365a17e1629f3aa15b0d786d#commitcomment-217295173) found no major or critical issues. The implementation fixes starter ordering, bounds plain text, rejects flat polygons, defines the palette and separates host acceptance.

Include a Signed-off-by line and the rights declaration in your PR description. The initial implementation review caught a workflow step inherited from the game site. Removed it, tested wrong versions, palettes, path bounds, flat paths and duplicated names, and refined small-building details.
