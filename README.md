# SWYNEX Embedded Systems Internship — Task 01
## Define interfaces | Simulated sensor monitor

This project specifies and implements a virtual sensor data interface for synthetic
temperature, voltage and current readings. Python reads CSV or JSON, validates the
six supplied fields, and writes a CSV with two additional fields. No hardware or
third-party dependencies are needed.

## Tools and setup
- Python 3.10 or later (tested with Python 3.12).
- Any editor, such as VS Code, and a terminal.
- Extract the ZIP and open the SWYNEX-Task-01 folder.

From that folder, run the following commands (Windows: replace `python` with
`py` if necessary):

```sh
python --version
python sensor_monitor.py data/practice-data.csv output/output.csv
python sensor_monitor.py data/mock-input.json output/mock-output.csv
python run_validation.py
```

The validation command runs all tests and regenerates both output files, the
completed validation spreadsheet, and the test log. It exits nonzero if any
validation group fails.

## Files

| File | Purpose |
|---|---|
| interface_spec.md | Main required deliverable; interface, types, units, rules and limitations |
| sensor_monitor.py | Working virtual interface implementation |
| run_validation.py | Executes and evaluates tests using the supplied template |
| data/practice-data.csv | Unchanged original synthetic dataset (24 records, 6 fields) |
| data/mock-input.json | Unchanged supplied alternate input |
| data/data-dictionary.csv | Unchanged original field definitions |
| data/validation-template.csv | Unchanged supplied validation template |
| output/output.csv | Processed practice dataset |
| output/mock-output.csv | Processed JSON dataset |
| output/validation-results.csv | Completed template plus one boundary test |
| output/test-log.txt | Actual command outcomes and test evidence |
| BEGINNER_GUIDE.md | Simple code explanation and submission steps |
| SUBMISSION_CHECK.md | Review against the supplied checklist |

The other three supplied files (task-brief.pdf, learning-guide.pdf and
submission-checklist.pdf) were reviewed and used to define requirements,
implementation steps and verification. They are not redistributed in this
GitHub package; keep your original copies separately.

## Original-to-output workflow
1. Read the input CSV/JSON without modifying it.
2. Check the presence, type and validity of the six required fields.
3. Map each sensor to a documented measurement unit.
4. Compare the value and threshold; retain the source status unchanged.
5. Write a separate eight-column output CSV.
6. Execute normal, missing-input, constraint-violation and threshold-equality tests.

## Assumptions and limitations
- Units were not specified by the supplied dictionary. For this simulation,
  temperature is °C, voltage is V, current is A. Threshold uses the same unit.
- Sensor names and status values are inferred from the supplied practice data.
- No field is silently filled in. Invalid batches are rejected. Prior output is
  not removed when validation fails.
- The threshold comparison is a demonstration, not a safety alarm.
- No hardware, real sensor acquisition, calibration, network, real-time
  guarantees or physical operating ranges are implemented.
- All provided and additional test data is synthetic. Additional invalid and
  equality examples are created temporarily by the validation script.

## Executed results

Both original data files produced identical results for 24 readings:
13 ABOVE, 11 BELOW and 0 AT_THRESHOLD. The original six fields were preserved.
Four validation groups (11 individual command runs) passed. The separate
synthetic equality case correctly produced AT_THRESHOLD. See output/test-log.txt
and output/validation-results.csv for the expected and observed outcomes.

## Submission
Review the interface specification, run the commands yourself, and upload only the
project files to your repository. Check that publishing this internship work is
permitted. Follow the internship portal's instructions to submit the repository
or shared file link. No account access, publishing or submission is automated.
