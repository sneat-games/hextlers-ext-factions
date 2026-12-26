---
format: https://specscore.org/feature-specification
status: In Review
---

# Feature: Community faction sets

> [SpecsCore.**Studio**](https://specscore.studio): | [Explore](https://specscore.studio/app/github.com/sneat-games/hextlers-ext-factions/spec/features/factions?op=explore) | [Edit](https://specscore.studio/app/github.com/sneat-games/hextlers-ext-factions/spec/features/factions?op=edit) | [Ask question](https://specscore.studio/app/github.com/sneat-games/hextlers-ext-factions/spec/features/factions?op=ask) | [Request change](https://specscore.studio/app/github.com/sneat-games/hextlers-ext-factions/spec/features/factions?op=request-change) |
**Status:** In Review
**Source Ideas:** —

## Summary

Publish original faction art as reviewed, declarative files.

## Problem

Players want to choose who they represent and recognise the same community artwork during play.

## Behavior

#### REQ: art

A public cosmetic extension holds one factions/{id}/set.json per contribution, with a stable lowercase ID, name, lore, creator, source declaration, AGPL-3.0-only licence and distinct settlement, city, knight and crest artwork. No scripts, URLs, external assets or rules. Use at most 32 filled paths per icon, each at most 512 ASCII characters, using M and L pairs with integer coordinates 0 to 64 and Z closure, and at most 32 points per path. Reject extra files, links, duplicate keys and duplicate icon geometry. A file is at most 32 KiB. Limit catalogue to 32 sets. Use a fixed palette with a separate player accent. The game clips each drawing to its own viewport. A metropolis adds the host crown to its faction city.

Require contributor sign-off, original work and human provenance and legibility review for incoming community art. Bundle only the reviewed commit and credited artwork. The game validates the locked data with no runtime downloads. It derives each piece from its current owner, with external seat numbers and coloured outlines independent of art. Both players can choose the same set. No match rules or bot advantages. Starter sets surround the selected seat in a six-hex ring. Expose additional contributions on subsequent pages.

## Acceptance Criteria

### AC: contribute

**Given** six original sets, **when** a contributor adds another valid set and the host updates its pin, **then** it appears without a code edit. Reject unbounded coordinates, path commands, unexpected files, duplicated geometry, script tags and wrong licensing. Check all 24 starter icons on desktop and phone, duplicate factions with different seats and converted knights. Inspect host layout and ownership in the game repository.

## Open Questions

How should alternative artwork licences and larger catalogues be handled?

---
*This document follows the https://specscore.org/feature-specification*
