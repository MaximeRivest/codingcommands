import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.colgrep_types import ColgrepResult


def colgrep(query: str) -> list[ColgrepResult]:
    result = subprocess.run(
        ["colgrep", "--json", query],
        capture_output=True,
        text=True,
        check=True,
    )
    data = json.loads(result.stdout)
    return [ColgrepResult.model_validate(item) for item in data]


results = colgrep("boilerplate")

first = results[0]

# These now autocomplete nicely:
print(first.score)
print(first.unit.file)
print(first.unit.code)
print(first.unit.imports)
