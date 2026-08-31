# Genuine initial failures

2026-08-31 initial standard check failed because condition identifiers in the stimulus mapping table did not use checker-required backticks. Semantic rows were present; corrected formatting and rerun. Initial apply_patch was rejected atomically for duplicate operations against a single path; no partial mutation occurred.

Parent pre-GUI review found and fixed capture invalidation-during-flip, potential finite-input numeric overflow, misleading invalidation reason, completed-row persistence during abort, and ready-screen cursor visibility. These were caught before native gates; pure/fake-loop tests are not physical input evidence.

Preflight deficiencies: the previous TAPS operation list did not register capture_pointer_pursuit, and QA profile counts/metadata needed correction. These were addressed before the archived five-gate attempt with parent-approved additive operation registration and2x3QA. Actual archived gate attempt1: standard/scripted/sampler/validate returned0; only QA rejected non-null response without keypress. Continuous pursuit now uses response=None and separate capture_status. All five attempt2 gates pass; gate_report_attempt1.json and original logs retained. Plotround2 initial agent PASS was superseded by parent ratio finding; rounds3/4 corrected redtarget and cursor scales before H validation.
H test attempt1: external Vite import.meta.url was HTTP rather than file and standalone test vitest type resolution failed. Fixed validation-root define/paths, not test scope reduction. Final40tests/ownedscopedtypes pass. An earlier pytest command used the wrong cwd and selected no tests; it is not counted as a pass. Global TypeScript failure listing is archived separately and remains disclosed.

