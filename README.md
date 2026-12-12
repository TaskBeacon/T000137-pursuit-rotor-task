# Pursuit Rotor

**T000137** · `pursuit-rotor-task` · behavior · Chinese/SimHei · v0.1.0 · released 2026-08-31.

| Metadata | Value |
|---|---|
| Name | Pursuit Rotor |
| Version | 0.1.0 |
| Date Updated | 2026-12-12 |
| PsyFlow Version | 8cbafd341b48a762c26e4f726b7f8373f1b43d7a |
| PsychoPy Version | 2025.2.4 |
| Modality | behavior |
| Language | Chinese |

## 1. Task Overview

An explicitly adapted mouse pursuit task for continuous tracking and immediate post-rest performance. Source geometry/speed/trial length come from Zhang et al.(2024), section2.3.3. Ammons(1947) is the supplied historical basis, but only its first-page publisher preview and abstract were accessible; this is not a mechanical-apparatus replication or normed assessment.

Requires PsyFlow's additive `capture_pointer_pursuit` API. The extension is published in TaskBeacon/psyflow commit `8cbafd341b48a762c26e4f726b7f8373f1b43d7a`. Install that revision (for example `python -m pip install git+https://github.com/TaskBeacon/psyflow.git@8cbafd341b48a762c26e4f726b7f8373f1b43d7a`) or use a sibling clone on PYTHONPATH. Development used an isolated clone named `psyflow-task137`, not a private dependency. Run `python main.py human`, `python main.py qa`, or `python main.py sim --config config/config_sampler_sim.yaml`. Operator must record device description, mouse hand and acceleration setting in config before research collection. Unknown defaults are exported as incomplete metadata. Keep device and settings fixed. No DPI or physical calibration is claimed.

## 2. Task Flow

![Task Flow](task_flow.png)

### Block-Level Flow

After the instructions, participants complete four acquisition trials, rest for 60 seconds, then complete four immediate post-rest trials.

### Trial-Level Flow

A stationary target appears at the top for 2 seconds. It then moves for 15 seconds. The first three trials in each block end with 5 seconds of rest. Responses cannot shorten tracking or rest.

### Controller Logic

There is no adaptive difficulty, feedback reward or randomized factor. Built-in BlockUnit schedules a single phase label in each chronological block. Trial IDs come from PsyFlow. Shared primitive owns pointer/display clocks, sampling, scoring and lifecycle; task code sequences phases and computes descriptive session differences.

Sampling occurs once per display update even for a stationary known mouse. Target command time, actual flip time, cursor observation time, target/cursor software coordinates, validity and invalidation epoch are preserved. Motion is elapsed-time driven. Native public window handlers track mouse motion/leave, deactivation and resize; absent support makes samples missing. A fresh movement establishes pointer validity. Escape aborts tracking; completed rows are preserved, incomplete current trial is not called complete.

## 3. Configuration Summary

### a. Subject Info

Enter a three-digit participant ID from 101 to 999. Record mouse description, hand and acceleration setting before collection.

### b. Window Settings

Native presentation uses a 1000 × 800 pixel gray window. Software coordinates do not establish physical calibration.

### c. Stimuli

The ring has a radius of 253 pixels. The red target and white cursor have radii of 25 and 3 pixels. Text uses SimHei. At startup, the task checks that the ring and target match the tracking parameters.

### d. Timing

The target rotates clockwise at 0.13 rotations per second. The schedule comprises 120 seconds of tracking, 16 seconds of preparation, 30 seconds of short breaks and a 60-second rest. These sum to 226 seconds, excluding instructions and software overhead. QA and simulation use six trials with 0.5 seconds of tracking each and 0.25 seconds between blocks.

The mock trigger map uses 1 and 2 for experiment start and end, 10 for preparation, 20 and 21 for acquisition onset and offset, 30 and 31 for post-rest onset and offset, and 40 for each rest.

### Scoring

Scoring uses left-hold time quadrature with valid endpoints and unchanged invalidation epoch. Gaps>100ms are wholly missing. Initial/terminal uncovered intervals are missing; timestamps beyond15s only close the preceding clipped interval. On-target duration divided by15s is an observed lower bound when coverage is incomplete. Also export observed-time proportion, observed/missing durations, coverage, maximum gap and sample count. RMS=sqrt(time-weighted squared distance/observed time). No observed time gives null RMS/observed proportion.

Raw phases include full `tracking_pursuit_samples`; reduced CSV has one row per logical trial. `practice_gain`=acquisition4-acquisition1; `post_rest_change`=retention1-acquisition4 for full-duration on-target proportion. RMS differences reverse subtraction so positive means smaller error. Summaries are null unless both rows coverage>=0.95. A single-session difference does not establish learning or consolidation.

### Data quality (unreleased update, 2026-12-12)

Every reduced row carries `subject_id` and `run_mode`. Native modes are `human`, `qa` and `sim`. Short QA and simulation sessions use acquisition 3 as their last practice trial. Use the run mode together with `synthetic_input` to separate validation data. A human-mode flag alone cannot establish participant provenance. Blank, unknown, unmeasured or default device entries leave `device_metadata_complete` false.

Session differences use the unique acquisition 1, acquisition 4 and retention 1 rows identified by `phase_name` and `trial_ordinal`. An absent, duplicate, aborted or incomplete endpoint suppresses its comparisons. Each endpoint requires finite coverage in [0.95, 1] by default. Invalid metrics suppress only their own differences. The configured ring, target and scoring geometry are checked before trial execution. Historical validation files predate these checks and the new row fields.

## 4. Methods (for academic publication)

Participants used an unchanged mouse and mouse hand to follow a red circular target. Orbit253softwarepx, target radius25softwarepx,0.13rotations/s and15s trial duration adapt the pursuit measure in Zhang et al.(2024). Four acquisition trials preceded60s rest and four immediate post-rest trials. Two-second preparation and five-second intertrial intervals are implementation inferences, not recovered Ammons parameters. Freihaut et al.(2021) supports computer-tracking context; its stress manipulation,25s duration and inside/outside ratio were not adopted.

Software timestamps do not measure photon onset or hardware mouse latency. Native pix and browser CSSpx are distinct software units; physical size, sensitivity, refresh rate and device differences limit comparisons. Synthetic responders and automated UI mouse events verify plumbing/rendering, not human skill or motor learning. [Logic audit](references/task_logic_audit.md), [parameter mapping](references/parameter_mapping.md), [stimulus mapping](references/stimulus_mapping.md), [references](references/references.md).

