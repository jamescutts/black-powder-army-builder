"""
Moves a Civil War battle from planned.ts (a battle still to come) to a written one: its painting into acw_art.json,
which the acw_18xx.py scripts read, its planned() entry out, and its JSON imported in index.ts in its place.

    python3 scripts/forces/acw_promote.py <battle-id> [<battle-id> ...]

Run it after the battle's JSON is written.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLANNED = ROOT / "src" / "data" / "battles" / "planned.ts"
INDEX = ROOT / "src" / "data" / "battles" / "index.ts"
ART = Path(__file__).resolve().parent / "acw_art.json"


def var_of(planned: str, battle_id: str) -> str:
    m = re.search(rf'export const (\w+) = planned\("{re.escape(battle_id)}",', planned)
    if not m:
        sys.exit(f"{battle_id} isn't in planned.ts")
    return m.group(1)


def promote(battle_id: str) -> None:
    planned = PLANNED.read_text()
    var = var_of(planned, battle_id)
    planned = re.sub(rf'export const {var} = planned\(.*?\);\n', "", planned, count=1, flags=re.S)
    art = re.search(rf'\n{var}\.art = (\{{.*?\n\}});\n', planned, flags=re.S)
    if art:
        arts = json.loads(ART.read_text()) if ART.exists() else {}
        arts[battle_id] = json.loads(art.group(1))
        ART.write_text(json.dumps(arts, ensure_ascii=False, indent=2) + "\n")
        planned = planned.replace(art.group(0), "\n", 1)
    PLANNED.write_text(planned)

    index = INDEX.read_text()
    head, sep, tail = index.partition('} from "./planned";')
    head = head.replace(f"\n  {var},\n", "\n", 1)
    index = head + sep + tail
    if f'from "./{battle_id}.json"' not in index:
        index = index.replace('import corunna from "./corunna.json";',
                              f'import corunna from "./corunna.json";\nimport {var} from "./{battle_id}.json";', 1)
    index = index.replace(f"\n  {var},\n", f"\n  {var} as HistoricalBattle,\n", 1)
    INDEX.write_text(index)
    print(f"{battle_id}: promoted as {var}{' with its painting' if art else ''}")


if __name__ == "__main__":
    for b in sys.argv[1:]:
        promote(b)
