"""Fail if an executed notebook has a code cell that did not run or produced an error."""
import json
import sys

with open(sys.argv[1], encoding="utf-8") as handle:
    cells = json.load(handle)["cells"]

code = [c for c in cells if c["cell_type"] == "code" and "".join(c["source"]).strip()]
not_run = [i for i, c in enumerate(code, 1) if c.get("execution_count") is None]
errors = [i for i, c in enumerate(code, 1)
          if any(o["output_type"] == "error" for o in c.get("outputs", []))]

if not code or not_run or errors:
    sys.exit(f"Validation failed: {len(code)} code cells, not run: {not_run}, errors: {errors}")
print(f"Validation passed: {len(code)} code cells executed without errors.")
