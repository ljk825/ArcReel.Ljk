from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lib.project.project_manager import get_project_manager


def main() -> int:
    if len(sys.argv) != 3:
        print(json.dumps({"ok": False, "error": "usage: project_name json_map"}, ensure_ascii=False))
        return 2
    project_name = sys.argv[1]
    mapping = json.loads(sys.argv[2])
    if not isinstance(mapping, dict):
        print(json.dumps({"ok": False, "error": "map_must_be_object"}, ensure_ascii=False))
        return 2
    manager = get_project_manager()

    def mutate(project: dict) -> None:
        project["asset_provider_map"] = mapping

    manager.update_project(project_name, mutate)
    print(json.dumps({"ok": True, "project": project_name, "keys": sorted(mapping)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
