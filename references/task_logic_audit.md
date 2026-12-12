# Pursuit Rotor pre-code task logic audit

Created 2026-08-31 before any task implementation. Historical design record. See the 2026-12-12 implementation note below.

## 1. Paradigm Intent

Continuous closed-loop mouse tracking of a target on a circular orbit; acquisition and immediate post-rest performance. This is an explicitly adapted computer protocol, not Ammons1947 replication, a mechanical-rotor norm, clinical measure, or proof of consolidation.

Provided source A: Ammons1947, DOI10.1037/h0054334, supplied PMID20267831. PubMed body inaccessible; APA-authorized publisher preview on ResearchGate contains only p393 introduction (percent time on target). Its abstract lists continuous pre-rest practice, one interpolated rest, and further practice but fractional durations are OCR-ambiguous. No original apparatus dimensions, speed or full methods have been verified.

Primary modern source Z: Zhang, Wilmut, Zhang & Wang2024, DOI10.3389/fpsyg.2024.1323798, full section2.3.3 verified at https://pmc.ncbi.nlm.nih.gov/articles/PMC10983849/ . Their separate PEBL pursuit measure has orbit radius253px, red disk radius25px, speed0.13rotations/s, four15s trials, preferred mouse hand, and proportion of15s on target. Section2.3.1 describes wiredmouse/60Hz for their different reach-to-click task; those details are NOT asserted to describe the PEBL task.

Supporting source F: Freihaut et al.2021 DOI10.3758/s13428-021-01568-8, author-hosted full paper verified. Their follow-circle task lasts25s, starts on entering the circle and changes color with inside status; it belongs to a stress protocol. Our protocol does not import their duration, start policy, stress induction, or inside/outside ratio.

## 2. Block/Trial Workflow

Instructions -> four acquisition trials -> fixed60s rest -> four immediate retention/reacquisition trials -> summary. Each trial is fixed2s ready screen with target stationary at top -> fixed15s tracking -> fixed5s rest (except acquisition4, which has the60s rest; no trailing rest after final trial). Eight logical rows. Main uses two BlockUnits, each4 trials, ordered identical orbit factors. No hidden random factors. These counts preserve the Z four-trial battery in each phase; second battery and intervals are explicit adaptation/inference.

No unlimited per-trial click gate and no criterion-triggered early stop; the circle begins at fixed tracking onset. No pointer buttons are required. Time is real monotonic elapsed, not frame count. Key escape/framework abort remains available. Default full browser session retains all120s tracking and60s principal rest; QA shortening is labeled and never full-protocol evidence.

## 3. Condition Semantics

acquisition / retention are chronological phase labels, not experimental randomized contrasts. Participant sees a thin gray circular guide, a red target moving clockwise from top at0.13rotations/s, and their white cursor. No mirror mapping, perturbation, target change or turn-dependent reward. Target red color stays constant; acquisition/retention wording is confined to the ready instruction. Native pix and web CSS-px are software display coordinates; neither physical centimeters nor degrees. Web does not scale the orbit; refuse a surface that cannot contain radius278px plus margin.

## 4. Response and Scoring Rules

Shared new opt-in capture_pointer_pursuit/capturePointerPursuit primitive owns pointer polling, target animation, clocks, standard stage records and cleanup. Collect one paired cursor/actually-commanded-target sample per visible animation/display update, even if mouse does not move. Samples include monotonic elapsed t, target_xy, cursor_xy or null, validity/reason. Target position for each draw uses real elapsed seconds: x=253sin(2pi*0.13t), y=253cos(2pi*0.13t). Native use predicted next-flip elapsed for displayed coordinates and log actual flip elapsed separately; web rAF timestamp is a software presentation schedule, not photon onset. Record geometry and surface dimensions.

Time weighting uses left-hold intervals [t_i,t_i+1) with dt; on-target iff Euclidean cursor-target distance<=25. Initial uncovered time and terminal uncovered time are missing. A gap>0.1s is wholly missing (no interpolation or capped fake observation), and invalid endpoint/state interrupts the interval. RMS=sqrt(sum(error_squared*dt)/observed_duration). on_target_proportion=on_target_duration/nominal15s is an observed lower bound if data missing; observed_on_target_proportion divides by observed time and is reported separately. Missing_duration, observed_duration, coverage, maximum_gap, sample_count, actual_elapsed and reason counts are exported. Zero observed duration=>RMS and observed proportion null; full-denominator proportion0 means no observed on-target time, not proven off-target behavior. No NaN/Inf exports.

Pointerleave/blur/hidden/resize is missing; elapsed motion continues and gap stays auditable. Web only pointerType mouse; stationary known mouse remains valid until explicit invalidation, not stale merely because no move event. After invalidation require a fresh in-surface mouse event. Surface geometry change invalidates remaining trial (avoids coordinate remapping mid-trial). Native window backend focus/mouse validity must be checked using public backend/window properties; any unavailable focus guarantee is disclosed and trial marked with capability metadata.

Task summary compares acquisition4-acquisition1 (practice gain) and retention1-acquisition4 (immediate post-rest change); produce null unless both rows coverage>=0.95. These are descriptive changes, not evidence of sleep/days retention or pure consolidation. RMS changes inverted for improvement. Session uses one selected mouse/hand and unchanged acceleration/sensitivity; operator supplies device description, hand and acceleration setting, unknown allowed only with quality limitation (no invented DPI claims).

## 5. Stimulus Layout Plan

Native window1000x800pix, graybackground; ring center(0,0), radius253; target radius25; whitecursor radius3. Text SimHei, ready/status centered at y340, height22, wrapWidth900. Ring+target fit within y±278. Instructions explicit newlines, max10lines. Web same CSS pixel geometry centered in available stage; minimum 600×650 CSS pixels in the final implementation. Responsive CSS text does not alter pursuit geometry. Final plots must show actual circle target/cursor, no mechanical apparatus.

## 6. Trigger Plan

experiment_start1/end2; ready10; acquisition pursuit20/close21; retention pursuit30/close31; rest40. New primitive receives onset and offset trigger and routes through framework, not task manual phase events. Synthetic input is explicitly marked; stages always persist duration and status without falsely calling cursor completion a keypress.

## 7. Architecture Decisions (Auditability)

Native43e52fb and weborigin91d0537 inspected. Existing trace uses static path, button drag and sample-meanRMS; existing reach uses static single target. Neither meets this task. Propose additive pure pointer_pursuit.py + public StimUnit capture method, mirrored pointerPursuit.ts plus additive config/op/renderer integration. Existing trace/reach/default stage behavior unchanged. Framework changes isolated origin-based worktrees, parent review before publication; task run_trial remains thin.

Native new method can reuse PsyFlow responder adapter with valid_key pursuit and profiles accurate/offtarget/omission ONLY for QA/sim. Synthetic samples never human/browser validation. Public browser trial uses real DOM events; operator automation permitted and marked as automation. New module API rejects invalid finite geometry, negative/zero durations, nonmonotonic input; owned tests cover stationary, unequal sampling, longgaps, invalidation, boundaries, coordinates, target timing at60/120Hz, cleanup and actual DOM event->plugin->recorder.

## 8. Inference Log

Explicit inferences: clockwise/topstart, guide ring/cursor styling, native/web softwarepixel alignment,2sready,5sbetween-trial rest,60sprincipalrest, repeat four-trialbattery, fixed-onset rather than enter-to-start,0.1sgapthreshold,0.95summarycoverage, left-hold time integration, device metadata. None is attributed as exact to A or Z. The implemented primitive and validation scope are documented in README.md.


### 2026-12-12 implementation note

Production uses acquisition 1, acquisition 4 and retention 1, selected by unique ordinal within each phase. Short validation sessions have three trials per phase, with acquisition 3 as the synthetic endpoint. Only completed, unaborted endpoints with finite coverage at or above the configured threshold and at most 1 contribute. Invalid TOT or RMS values suppress only that metric. Valid comparisons with unrelated endpoints are retained. Reduced rows now identify the subject and run mode. The web port reports demo runs separately from human mode.
