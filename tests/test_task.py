from pathlib import Path
from types import SimpleNamespace
import importlib.util
import sys
import pandas as pd
import pytest

ROOT=Path(__file__).parents[1]
sys.path.insert(0,str(ROOT))
import main as task
from src.utils import session_summary

def test_summary_requires_coverage_and_preserves_sign():
    rows=[dict(phase_name='acquisition',coverage=1,on_target_proportion=.2,rms_error=20),
          dict(phase_name='acquisition',coverage=1,on_target_proportion=.5,rms_error=10),
          dict(phase_name='retention',coverage=1,on_target_proportion=.6,rms_error=8)]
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
