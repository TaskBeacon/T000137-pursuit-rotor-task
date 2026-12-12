from pathlib import Path
from types import SimpleNamespace
import importlib.util
import sys
import pandas as pd
import numpy as np
import pytest

ROOT=Path(__file__).parents[1]
sys.path.insert(0,str(ROOT))
import main as task
from src.utils import session_summary, validate_settings, device_metadata_complete

def endpoints():
    return [dict(phase_name='acquisition',trial_ordinal=1,tracking_completed=True,coverage=1,on_target_proportion=.2,rms_error=20),
          dict(phase_name='acquisition',trial_ordinal=4,tracking_completed=True,coverage=1,on_target_proportion=.5,rms_error=10),
          dict(phase_name='retention',trial_ordinal=1,tracking_completed=True,coverage=1,on_target_proportion=.6,rms_error=8)]


def test_summary_requires_coverage_and_preserves_sign():
    rows=endpoints()
    result=session_summary(rows)
    assert result['practice_gain']==pytest.approx(.3)
    assert result['post_rest_change']==pytest.approx(.1)
    assert result['rms_practice_gain']==10 and result['rms_post_rest_change']==2
    rows[-1]['coverage']=.9
    assert session_summary(rows)['post_rest_change'] is None

def test_human_startup_real_block_preserves_completed_rows_on_abort(monkeypatch,tmp_path):
    # Real human branch and real BlockUnit; GUI and trial are deliberately mocked.
    class Sub:
        def __init__(self,*a):pass
        def collect(self):return {'subject_id':137}
    class Bank:
        def __init__(self,*a):pass
        def preload_all(self):return self
        def get(self,*a):return object()
    class Unit:
        def __init__(self,*a,**k):pass
        def add_stim(self,*a):return self
        def wait_and_continue(self,**k):return self
    closed=[]
    monkeypatch.setattr(task,'SubInfo',Sub);monkeypatch.setattr(task,'StimBank',Bank);monkeypatch.setattr(task,'StimUnit',Unit)
    monkeypatch.setattr(task,'initialize_triggers',lambda *a,**k:SimpleNamespace(send=lambda *a:None,close=lambda:closed.append('triggers')))
    def initialize(settings):
        settings.res_file=str(tmp_path/'result.csv');settings.json_file=str(tmp_path/'settings.json')
        return SimpleNamespace(close=lambda:closed.append('window'),mouseVisible=False),object()
    monkeypatch.setattr(task,'initialize_exp',initialize)
    def trial(win,kb,settings,condition,bank,triggers,ordinal,phase):
        if ordinal==3:raise KeyboardInterrupt('deliberate test interruption')
        return dict(trial_id=ordinal,phase_name=phase,trial_ordinal=ordinal)
    monkeypatch.setattr(task,'run_trial',trial)
    with pytest.raises(KeyboardInterrupt):task.run(SimpleNamespace(mode='human',config_path=ROOT/'config/config.yaml'))
    rows=pd.read_csv(tmp_path/'result.csv')
    assert rows['trial_ordinal'].tolist()==[1,2]
    assert len(rows)==2 and closed==['triggers','window']

def test_exact_endpoints_and_separate_short_protocol():
    rows = endpoints()[::-1]
    rows[1]['coverage'] = .95
    assert session_summary(rows)['rms_post_rest_change'] == 2
    assert session_summary(rows+[rows[1]])['practice_gain'] is None
    rows[1]['trial_ordinal'] = 3
    assert all(v is None for v in session_summary(rows).values())
    assert session_summary(rows, trials_per_block=3)['rms_practice_gain'] == 10


@pytest.mark.parametrize('bad', [dict(coverage=None), dict(coverage=float('nan')),
    dict(coverage=1.1), dict(tracking_aborted=True), dict(tracking_completed=False)])
def test_unusable_endpoints_do_not_suppress_unrelated_gain(bad):
    rows = endpoints()
    rows[2].update(bad)
    result = session_summary(rows)
    assert result['practice_gain'] == pytest.approx(.3)
    assert result['post_rest_change'] is result['rms_post_rest_change'] is None


def test_invalid_metrics_and_protocol_guards():
    rows = endpoints()
    rows[0]['rms_error'] = float('inf')
    assert session_summary(rows)['rms_practice_gain'] is None
    assert session_summary(rows)['practice_gain'] == pytest.approx(.3)
    with pytest.raises(ValueError, match='coverage'):
        session_summary(rows, float('nan'))
    cfg = task.load_config(str(ROOT/'config/config.yaml'))
    settings = task.TaskSettings.from_dict(cfg['task_config'])
    validate_settings(settings, cfg['stim_config'])
    settings.target_radius = 20
    with pytest.raises(ValueError, match='geometry'):
        validate_settings(settings, cfg['stim_config'])
    settings.mouse_hand, settings.acceleration_setting = 'right', 'off'
    for value in ('', None, ' unknown ', 'operator_not_recorded', 'not_measured'):
        settings.device_description = value
        assert not device_metadata_complete(settings)
    settings.device_description = 'USB mouse'
    assert device_metadata_complete(settings)


def test_finite_numpy_metrics_remain_json_serializable():
    import json
    rows = endpoints()
    rows[0].update(coverage=np.float64(.99), rms_error=np.float32(20))
    result = session_summary(rows)
    assert json.loads(json.dumps(result, allow_nan=False))['rms_practice_gain'] == 10
    rows[0]['coverage'] = True
    assert session_summary(rows)['practice_gain'] is None
