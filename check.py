"""A data-only format. Never ingest SVG markup, scripts or external resources."""
import json
from pathlib import Path
import re

STARTERS = ['highvale', 'ashhorn', 'starwood', 'ironroot', 'tidekin', 'skyreach']
PALETTE = {'ink', 'gold', 'snow', 'accent', 'pine', 'rust', 'mist'}
SLOTS = {'city', 'settlement', 'knight', 'crest'}


def require(ok, what):
    if not ok:
        raise ValueError(what)


def unique(pairs):
    require(len(pairs) == len(dict(pairs)), "Repeated property")
    return dict(pairs)


def polygon(data):
    require(type(data) == str and len(data) <= 512 and re.fullmatch(
        r'M[0-9]{1,2} [0-9]{1,2}(L[0-9]{1,2} [0-9]{1,2}){2,31}Z', data), "Path syntax")
    points = [tuple(map(int, pair.split())) for pair in data[1:-1].split('L')]
    require(max(max(p) for p in points) <= 64, "Coordinate")
    require(sum(x*b-y*a for (x,y),(a,b) in zip(points, points[1:]+points[:1])), "Flat path")
    return tuple(points)


# specscore:implements feature/factions#req:art
def parse(raw, slug, seen):
    require(len(raw) <= 32768, "Size")
    obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    require(type(obj) == dict and set(obj) == {
        'schema','id','name','lore','author','source','license','art'}, "Schema")
    require(type(obj['schema']) == int and obj['schema'] == 1, "Version")
    require(obj['id'] == slug and re.fullmatch(r'[a-z][a-z0-9-]{1,23}', slug), "ID")
    require(obj['license'] == "AGPL-3.0-only", "Licence")
    for key, limit in [('name',20),('lore',88),('author',60),('source',140)]:
        value = obj[key]
        require(type(value) == str and 0 < len(value) <= limit and
                re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 ,.'-]*", value), key)
    art = obj['art']
    require(type(art) == dict and set(art) == SLOTS, "Art")
    for layers in art.values():
        require(type(layers) == list and 1 <= len(layers) <= 32, "Layers")
        shapes = []
        for layer in layers:
            require(type(layer) == list and len(layer) == 2 and
                    type(layer[0]) == str and layer[0] in PALETTE, "Palette")
            shapes.append(polygon(layer[1]))
        key = tuple(shapes)
        require(key not in seen, "Repeated geometry")
        seen.add(key)
    return obj


def catalogue(root):
    require(root.is_dir() and not root.is_symlink(), 'Root')
    files = list(root.iterdir())
    require(len(files) <= 32, "Count")
    items, seen = {}, set()
    for folder in files:
        require(not folder.is_symlink() and folder.is_dir(), "Folder")
        file = folder / 'set.json'
        require(list(folder.iterdir()) == [file] and file.is_file() and not file.is_symlink()
                and file.stat().st_size <= 32768, "Inventory")
        items[folder.name] = parse(file.read_bytes(), folder.name, seen)
    require(len({x['name'].strip().lower() for x in items.values()}) == len(items), 'Repeated name')
    require(set(STARTERS) <= set(items), "Missing starter")
    return [items[x] for x in STARTERS + sorted(set(items)-set(STARTERS))]


if __name__ == '__main__':
    print([x['id'] for x in catalogue(Path("factions"))])
