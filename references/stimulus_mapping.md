# Stimulus Mapping

All stimuli are configured primitives; no external stimulus assets.

## Mapping Table

| Condition | Stage/Phase | Stimulus IDs | Participant-Facing Content | Source Paper ID | Evidence (quote/figure/table) | Implementation Mode | Asset References | Notes |
|---|---|---|---|---|---|---|---|---|
| `acquisition` | ready | ring,target,ready_acquisition | Static red circle at top of gray orbit; prepare mouse | Z | section2.3.3 disk/orbit | psychopy_builtin | config circle/text |2s inferred |
| `acquisition` | tracking | ring,target,cursor,tracking_label | Red target moves clockwise; white mouse cursor | Z | section2.3.3 | psychopy_builtin | config circle/text |15s; no click/hold |
| `acquisition` | iti | iti | Relax mouse hand before next trial | A,Z | Practice/rest principle; no exact interval | psychopy_builtin | config text |5s inferred after1-3 |
| `acquisition` | retention_rest | retention_rest | Relax60s without tracking | A | Pre/post rest principle only | psychopy_builtin | config text |60s inference |
| `retention` | ready | ring,target,ready_retention | Same static geometry after rest | Z,A | Repeat battery adaptation | psychopy_builtin | config circle/text |2s inferred |
| `retention` | tracking | ring,target,cursor,tracking_label | Identical movement and cursor mapping | Z,A | Repeat battery adaptation | psychopy_builtin | config circle/text |4x15s; same device |
| `retention` | iti | iti | Relax mouse hand | A,Z | New fixed interval | psychopy_builtin | config text |5s after1-3 |
| acquisition,retention | instruction/good_bye | instruction,good_bye | Chinese method/limitations and start/end messages | A,Z,F | Authored localization | psychopy_builtin | config text |SimHei; no norm feedback |

Accepted implementation modes:
- `psychopy_builtin`
- `generated_reference_asset`
- `licensed_external_asset`

Decision rule:
- Participant-facing text should be configured in `config/*.yaml` stimuli and referenced via stimulus IDs.
