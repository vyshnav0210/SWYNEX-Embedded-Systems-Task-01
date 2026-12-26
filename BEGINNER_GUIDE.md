# Beginner guide

## What is a virtual sensor interface?
A contract describing how a simulated sensor provides information to our program.
For example, a voltage reading needs a sample ID, timestamp, sensor type, value,
threshold and status. We map voltage to volts (V).

## How the code works
- FIELDS: lists the six required input fields.
- UNITS: a dictionary mapping a sensor name to its unit.
- load_records(): opens the CSV or JSON and returns a list of readings.
- finite_number(): checks that a reading is a real finite number for comparison.
- validate(): checks every field against the interface contract.
- process(): checks each record, adds the unit and compares the value with its
  threshold. It preserves the existing status.
- main(): accepts input and output paths and saves the processed CSV.
- run_validation.py: executes the program, compares the observed output to
  independent expected data and fills the validation result CSV.

Example: SAMPLE-0001 has voltage 42 and threshold 60. Our simulated unit is V,
and 42 < 60, so the threshold result is BELOW. The original status stays open.

## Run in VS Code (Windows)
1. Extract the ZIP. Open VS Code, select File > Open Folder and choose
   SWYNEX-Task-01.
2. Open Terminal > New Terminal.
3. Run `python --version` (or `py --version`).
4. Run `python sensor_monitor.py data/practice-data.csv output/output.csv`.
5. Run `python run_validation.py`. Confirm the message says 4/4 groups passed.
6. Open output/output.csv and output/validation-results.csv.
7. Optionally capture your own terminal screenshot as additional evidence.

## GitHub submission
1. Sign in to GitHub and create a repository, e.g.
   swynex-embedded-systems-task-01.
2. Choose visibility according to the internship's instructions and permission
   to publish the synthetic data. Use private if public sharing is not authorized.
3. Use the repository's file upload feature to upload the extracted project
   contents, keeping the data/ and output/ folders. Do not upload your ZIP alone.
4. Commit the files and verify README.md, interface_spec.md, Python scripts,
   data and output files are visible. Keep credentials and personal data out.
5. Copy the repository URL. Verify the reviewer can access the repository
   (grant the required access if private).
6. Paste that URL into the internship task submission form as instructed.
   The repository and internship form have not been created or submitted here.

## Possible viva questions

1. What is the main objective? Define a virtual sensor interface and its units.
2. Why use simulated data? We can validate the interface without physical hardware.
3. What units did you choose? °C, V and A; they are documented assumptions.
4. What happens if data is missing? The batch is rejected with an error.
5. What happens if the value equals threshold? AT_THRESHOLD is produced.
6. Why preserve the original status? It is a source field with its own meaning;
   the threshold result is a separate derived field.
7. What are the limitations? No physical sensors, calibration or real-time operation.

## LinkedIn draft (post after reviewing and completing your own submission)

I have completed Task 01 — Define Interfaces — as part of my Embedded Systems
Internship at SWYNEX Technologies.

In this project, I worked on a simulated sensor monitor using Python and
defined a virtual interface for temperature, voltage and current readings.
I explored data validation, measurement units, CSV/JSON input handling and
threshold comparisons.

The project processed 24 synthetic sensor readings and passed four validation
test groups, including empty input and invalid data.

GitHub: [Your repository link]

#EmbeddedSystems #Python #Internship #SensorMonitoring #SWYNEX
