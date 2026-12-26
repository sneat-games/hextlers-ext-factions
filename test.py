from check import catalogue, parse, STARTERS
import json
from pathlib import Path
import tempfile
import shutil


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("Invalid catalogue accepted")


# specscore:verifies feature/factions#ac:contribute
root = Path("factions")
initial = catalogue(root)
raw = (root / "highvale/set.json").read_bytes()
for old, new in [(b'"schema"', b'"id":"x","schema"'),(b'Highvale', b'<script>'),
                 (b'AGPL-3.0-only', b'other'),(b'"M', b'"M91 80L'),(b'"M', b'"H')]:
    reject(parse, raw.replace(old,new,1), "highvale", set())
for bad in [["pink","M1 1L4 2L5 0Z"],["gold","M1 1L2 2L3 3Z"],["snow","M1 1"+"L2 3"*33+"Z"]]:
    broken=json.loads(raw)
    broken["art"]["crest"][0]=bad
    reject(parse,json.dumps(broken).encode(),"highvale",set())
reject(parse,json.dumps(dict(json.loads(raw),schema=True)).encode(),"highvale",set())
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"art"
    shutil.copytree(root, path)
    folder = path/"aardvark"
    folder.mkdir()
    item = json.loads(raw)
    item['id'] = folder.name
    dest = folder/"set.json"
    dest.write_text(json.dumps(item))
    reject(catalogue, path)
    for layers in item["art"].values():
        layers.append(["gold","M1 1L4 2L5 0Z"])
    dest.write_text(json.dumps(item))
    reject(catalogue, path)
    item["name"] = "Aardvark"
    dest.write_text(json.dumps(item))
    assert catalogue(path) == initial + [item]
    (folder/"extra").touch()
    reject(catalogue, path)
    (folder/"extra").unlink()
    dest.unlink()
    dest.symlink_to((root/"highvale/set.json").resolve())
    reject(catalogue, path)
print("Community extension and invalid data checks passed")
