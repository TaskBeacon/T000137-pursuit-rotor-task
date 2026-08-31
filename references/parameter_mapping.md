# Parameter Mapping

## Mapping Table

| Parameter ID | Config Path | Implemented Value | Source Paper ID | Evidence (quote/figure/table) | Decision Type | Notes |
|---|---|---|---|---|---|---|
| orbit | task.orbit_radius | 253 software px | Z | section2.3.3 | adapted | Native pix/web CSSpx, not physical size |
| target | task.target_radius | 25 software px | Z | section2.3.3 | adapted | Radius, not diameter |
| speed | task.rotations_per_second | 0.13 | Z | section2.3.3 | direct | Elapsed-time speed |
| trial | timing.tracking_duration | 15 s | Z | section2.3.3 | direct | No early response termination |
| count | task.total_trials | 8:4+4 | Z,A | Z four-trial battery; A pre/post rest principle | adapted | Repeat-battery adaptation |
| ready | timing.ready_duration | 2 s | Z | Not specified for pursuit | inferred | Target top stationary |
| iti | timing.iti_duration | 5 s after trials1-3 | A,Z | Not verified in these sources | inferred | Relaxation interval |
| retention_rest | timing.retention_rest_duration | 60 s after acquisition4 | A | Pre/post rest principle only | inferred | Immediate performance, not delayed consolidation |
| gap | task.max_gap_s | 0.1 s | Z,F | Measurement implementation decision | inferred | Whole long intervals missing |
| summary | task.summary_min_coverage | 0.95 | Z | New quality rule | inferred | Both compared rows need coverage |
| device | task.device_description / mouse_hand / acceleration_setting | operator_not_recorded | Z,F | Mouse/device specificity | inferred | Missing metadata flagged; same mouse/hand/settings requested |
| units | window.units | pix | Z | Computer-pixel parameterization | adapted | No physical calibration/mechanical norms |
| validation | QA/sim timing | 0.5s pursuit;0.25s rest | A,Z | Not research protocol | inferred | Synthetic mechanism checks only |
