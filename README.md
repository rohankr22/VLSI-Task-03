# VLSI Design Internship — Task 03: Simulate Testbench

## Deliverables
- `digital_controller.v`: synthesizable combinational RTL.
- `tb_digital_controller.v`: Verilog testbench with all 16 supplied vectors and expected-output checks.
- `run_simulation.py`: portable reference simulator; regenerates `simulation_results.csv` and console output.
- `simulation_results.csv`: observed-vs-expected results for all 16 supplied rows.
- `validation_results.csv`: three required validation scenarios.
- `simulation_evidence.png`, `console_log.txt`: readable evidence.
- `practice_data_original.csv`: preserved copy of the supplied input.
- `README.md`: setup, assumptions, workflow and limitations.

## Inferred behavior / design assumption
The supplied truth table supports `output_y = (~reset) & enable & input_a & input_b`.
This is inferred from the provided vectors, not an independently supplied RTL specification. Reset is treated as active-high and forces output low. The output is high only for reset=0, enable=1, input_a=1 and input_b=1.

## Setup and run
Requires Python 3.9+; no third-party packages are needed to run the reference simulator:
```bash
python run_simulation.py
```
The Verilog RTL and testbench are provided for an HDL simulator such as Icarus Verilog:
```bash
iverilog -g2012 -o sim digital_controller.v tb_digital_controller.v
vvp sim
```
The current generated evidence was produced by the portable Python behavioral simulation. An HDL simulator was not installed in the preparation environment, so the Verilog testbench is supplied but an Icarus/ModelSim waveform or simulator-native transcript is not claimed.

## Validation
1. Normal vector T08: expected 1, observed 1 — PASS.
2. Missing-input test: blank `input_b` is rejected; no silent default is applied — PASS (input-validation behavior).
3. Constraint test: `input_a=2` is rejected because all control/data inputs are constrained to binary 0/1 — PASS (input-validation behavior).

All 16 supplied practice vectors match the inferred behavior (16/16). See `simulation_results.csv` and `simulation_evidence.png`.

## Inputs, units, assumptions
Fields: `case_id` (text identifier); `reset`, `enable`, `input_a`, `input_b`, `expected_output` (unitless binary values).
Synthetic practice data only. Valid domain for each signal is {0,1}. Missing or non-binary values are rejected, not imputed.

## Workflow / changes
1. Read original practice data and dictionary.
2. Preserve original input as `practice_data_original.csv`.
3. Infer a minimal combinational baseline from the supplied truth table because no preceding task output/RTL was supplied.
4. Simulate each row; compare observed output against expected output.
5. Run missing-input and out-of-domain validation checks.
6. Save results, validation evidence and documentation.

## Limitations
- The task package does not specify a clock, sequential behavior, timing constraints, or detailed reset polarity. A combinational, active-high-reset interpretation is an explicit assumption.
- The truth table contains only 16 binary combinations; it does not establish analog, timing, metastability, or hardware behavior.
- Python simulation verifies the stated Boolean model. Run the included Verilog testbench in an HDL simulator for simulator-native HDL evidence before treating that environment-specific step as independently verified.
