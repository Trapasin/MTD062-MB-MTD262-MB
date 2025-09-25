import json, os, sys, csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def ok(msg): print(f"[OK] {msg}")
def fail(msg): print(f"[FAIL] {msg}"); sys.exit(1)

# 1) JSON validity (exclude .jsonc)
for p in ROOT.rglob("*.json"):
    try:
        with open(p, "r", encoding="utf-8") as f:
            json.load(f)
        ok(f"JSON valid: {p.relative_to(ROOT)}")
    except Exception as e:
        fail(f"Invalid JSON: {p} -> {e}")

# 2) YAML validity (if any .yml/.yaml files)
try:
    import yaml
    for p in ROOT.rglob("*.yml"):
        with open(p, "r", encoding="utf-8") as f:
            yaml.safe_load(f)
        ok(f"YAML valid: {p.relative_to(ROOT)}")
    for p in ROOT.rglob("*.yaml"):
        with open(p, "r", encoding="utf-8") as f:
            yaml.safe_load(f)
        ok(f"YAML valid: {p.relative_to(ROOT)}")
except Exception as e:
    fail(f"YAML parsing failed: {e}")

# 3) Registries headers check
inputs_csv = ROOT / "registries" / "modbus_input_registers.csv"
holding_csv = ROOT / "registries" / "modbus_holding_registers.csv"

expected_inputs = ["addr_hex","plc_addr","name","range","resolution","unit","notes"]
expected_holding = ["addr_hex","plc_addr","name","range","resolution","unit","default"]

def check_csv_headers(path: Path, expected: list):
    if not path.exists():
        fail(f"Missing CSV: {path}")
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        headers = next(reader, [])
    if headers != expected:
        fail(f"CSV headers mismatch in {path.name}: got {headers} expected {expected}")
    else:
        ok(f"CSV headers OK: {path.name}")

check_csv_headers(inputs_csv, expected_inputs)
check_csv_headers(holding_csv, expected_holding)

ok("All validations passed.")
