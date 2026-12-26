# Interface specification — Task 01: Define interfaces

**Project:** Simulated sensor monitor | **Version:** 1.0 | **Data:** synthetic

## 1. Virtual sensor interface

The virtual sensor is a file-based software interface, not a physical driver. Each
reading is one record with six required fields. CSV uses the documented header;
JSON uses an array of objects with these same six keys. The Python functions
`load_records(path)`, `validate(record)` and `process(records)` implement the
contract. No GPIO, ADC, I2C, SPI, UART or hardware is needed.

| Sensor identifier | Measurement | Unit (design assumption) |
|---|---|---|
| temperature | Temperature | degrees Celsius (°C) |
| voltage | Electrical potential | volts (V) |
| current | Electrical current | amperes (A) |

Both value and threshold use the unit associated with the sensor. The supplied
dictionary describes fictional values, not physical units; the above mappings are
explicit simulation assumptions, not actual readings or calibrated limits.

## 2. Input contract

| Field | Type | Example | Rule |
|---|---|---|---|
| sample_id | Text | SAMPLE-0001 | Nonblank, retained as text |
| timestamp | ISO date/time text | 2026-01-01T08:00:00Z | Nonblank, parseable with time and timezone |
| sensor | Text enum | voltage | temperature, voltage or current (lowercase) |
| value | Finite numeric | 42 | CSV numeric text or JSON number/numeric text; no null, boolean, NaN or infinity |
| threshold | Finite numeric | 60 | Same numeric rules and unit as value |
| status | Text enum | open | open, pending or closed (lowercase); preserve original |

All six keys must be present, with no unexpected fields. No default values are
inserted. The status values are inferred from the observed data; the original
status does not signify a sensor alarm. No physical range or unique-ID constraint
is assumed because the task does not define one.

## 3. Output contract

The output CSV keeps the original six fields in their original order and adds:

| Field | Type | Rule |
|---|---|---|
| unit | Text | Sensor-specific unit symbol from section 1 |
| threshold_result | Text enum | ABOVE if value > threshold; AT_THRESHOLD if equal; BELOW otherwise |

Example input: SAMPLE-0001,2026-01-01T08:00:00Z,voltage,42,60,open

Example output: SAMPLE-0001,2026-01-01T08:00:00Z,voltage,42,60,open,V,BELOW

The comparison is an optional demonstration of the interface, not an alarm or a
physical safety threshold. Numerical comparisons use Python floating point.

## 4. Workflow and error handling

```text
Original CSV or JSON -> load -> validate all records -> attach unit
                     -> compare value to threshold -> output CSV
Invalid/empty input -> clear ERROR message, nonzero exit, no new output
```

The program validates the complete batch before writing. If validation fails, an
existing output file remains untouched (it may be stale); use a fresh output path
when testing. Input and output paths must differ. File I/O failures are reported;
writes are not transactional if the operating system fails mid-write.

## 5. Validation

T01: run all supplied CSV rows and verify all six fields, units and threshold results.
T02: reject a missing file and an empty CSV.
T03: reject an unsupported synthetic sensor identifier, missing value, invalid
numeric value and other invalid examples. See output/validation-results.csv and
output/test-log.txt for actual evidence.

## 6. Limitations

Software-only batch simulation; no actual hardware, communication protocol,
calibration, sampling-rate guarantee, real-time operation, or physical safety
assessment. Sensor and status enums are limited to observed practice values.
