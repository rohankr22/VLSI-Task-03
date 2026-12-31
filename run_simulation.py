#!/usr/bin/env python3
"""Portable reference simulation for the supplied synthetic controller vectors."""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def simulate(reset, enable, input_a, input_b):
    vals=[reset,enable,input_a,input_b]
    if any(v not in (0,1) for v in vals):
        raise ValueError("All inputs must be binary (0 or 1)")
    return int((not reset) and enable and input_a and input_b)
with open(ROOT/"practice_data_original.csv", newline="") as f:
    rows=list(csv.DictReader(f))
out=[]
for r in rows:
    observed=simulate(*(int(r[k]) for k in ("reset","enable","input_a","input_b")))
    expected=int(r["expected_output"])
    out.append({**r,"observed_output":observed,"pass_fail":"PASS" if observed==expected else "FAIL"})
with open(ROOT/"simulation_results.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print("case reset en A B | expected observed result")
for r in out:
    print(f'{r["case_id"]:>3}   {r["reset"]}    {r["enable"]}  {r["input_a"]} {r["input_b"]} |    {r["expected_output"]}        {r["observed_output"]}    {r["pass_fail"]}')
print(f"SUMMARY: {len(out)} tests, {sum(r['pass_fail']!='PASS' for r in out)} failures")
# Validation V02: blank field must be rejected, never silently imputed.
try:
    simulate(0,1,1,"")
except (ValueError, TypeError):
    print("V02 MISSING INPUT: REJECTED as expected")
# Validation V03: out-of-domain value must be rejected.
try:
    simulate(0,1,2,1)
except ValueError:
    print("V03 CONSTRAINT: REJECTED as expected (binary inputs only)")
