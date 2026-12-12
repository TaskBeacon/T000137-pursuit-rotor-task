"""Pursuit protocol checks and descriptive summaries. PsyFlow owns sampling."""
from math import isfinite
from numbers import Real


def _finite(value):
    return isinstance(value, Real) and not isinstance(value, bool) and isfinite(value)


def _validate_threshold(value):
    if not _finite(value) or not 0 < value <= 1:
        raise ValueError('summary_min_coverage must be in (0, 1]')


def device_metadata_complete(settings):
    fields = ('device_description', 'mouse_hand', 'acceleration_setting')
    values = (getattr(settings, key, None) for key in fields)
    return all(isinstance(value, str) and value.strip().lower() not in
               ('', 'operator_not_recorded', 'not_measured', 'unknown') for value in values)


def session_summary(rows, min_coverage=.95, trials_per_block=4):
    """Use exact, unique endpoints, even if rows are reordered or incomplete."""
    _validate_threshold(min_coverage)

    def endpoint(phase, ordinal):
        matches = [row for row in rows if row.get('phase_name') == phase
                   and row.get('trial_ordinal') == ordinal]
        if len(matches) != 1:
            return None
        row = matches[0]
        coverage = row.get('coverage')
        if not _finite(coverage) or not min_coverage <= coverage <= 1:
            return None
        if row.get('tracking_aborted') or row.get('tracking_completed') is not True:
            return None
        return row

    def change(start, end, key):
        if start is None or end is None:
            return None
        a, b = start.get(key), end.get(key)
        if not _finite(a) or not _finite(b) or min(a, b) < 0:
            return None
        if key == 'rms_error':
            return float(a) - float(b)
        return float(b) - float(a) if max(a, b) <= 1 else None

    first = endpoint('acquisition', 1)
    last = endpoint('acquisition', trials_per_block)
    after_rest = endpoint('retention', 1)
    return dict(practice_gain=change(first, last, 'on_target_proportion'),
                post_rest_change=change(last, after_rest, 'on_target_proportion'),
                rms_practice_gain=change(first, last, 'rms_error'),
                rms_post_rest_change=change(last, after_rest, 'rms_error'))


def validate_settings(settings, stimuli, allow_short=False):
    if (settings.conditions != ['acquisition', 'retention'] or settings.total_blocks != 2
            or settings.total_trials != (6 if allow_short else 8)):
        raise ValueError('Expected two ordered phases with four trials each (three for QA/sim)')
    _validate_threshold(settings.summary_min_coverage)
    for key, radius, pos in [('ring', settings.orbit_radius, [0, 0]),
                             ('target', settings.target_radius, [0, settings.orbit_radius])]:
        stim = stimuli[key]
        if (settings.units != 'pix' or stim.get('units') != 'pix' or stim.get('type') != 'circle'
                or stim.get('radius') != radius or stim.get('pos') != pos):
            raise ValueError(f'{key} must match pursuit geometry in software pixels')
