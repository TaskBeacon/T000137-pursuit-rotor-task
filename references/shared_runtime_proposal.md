# Additive pursuit primitive proposal (pre-code)

Purpose: support the task's genuinely moving target and time-weighted measure without repurposing trace/reach or putting generic animation/pointer infrastructure into T/H.

Native changes in new origin-based psyflow-task137 worktree: public StimUnit.capture_pointer_pursuit(target,cursor,orbit_radius,target_radius,rotations_per_second,duration,max_gap_s,onset_trigger,offset_trigger); pure pointer_pursuit.py shared geometry/scoring/syntheticQA helper; tests. Render loop stays framework-owned, uses elapsed time rather than nframes termination. Standard .set_state/.to_dict, trialcontext, triggeronflip and responder adapter maintained.

Web changes only in psyflow-web-task137 (origin91d0537): core/pointerPursuit.ts pure metrics + types/export; StimUnit additive capturePointerPursuit method and CompiledStage optional pursuitconfig/op; jspsych pointerPursuitSurface module owns SVG circles/rAF/pointer lifecycle and delivers metrics to existing PsyflowStagePlugin finish; runtime forwards optional pursuit fields to recorder. No changes to legacypointer algorithms or defaults, no custom task shell/directjsPsych.

Separate additive op means ordinary stage runs unchanged. Native/window close/abort and web cleanup must stop polling and listeners. Geometry takes softwarepixels explicitly, not deg conversion of old pointer APIs. Fixedradius prevents silent responsive speed/size changes.

Review requirements: scientific source scope/adaptations, weighting/invalidinterval definition, actual vs scheduled display timestamps, no 'physical' mouse coordinates claim, fixed/rest semantics, module seam before coding. Parent should independently rerun pure tests/typechecks and review narrow diff before either shared repo push.
