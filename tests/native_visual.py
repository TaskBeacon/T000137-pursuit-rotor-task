"""Actual native human startup/rendering with disclosed OS cursor automation.

Shortened diagnostic durations, ordinary human branch; synthetic subject137.
Instruction/exit are advanced via show() only in this harness. NOT human skill.
Requires an exclusive desktop lease. Captures only actual task OpenGL frames.
"""
from pathlib import Path
from types import SimpleNamespace
import ctypes,math,sys,yaml
ROOT=Path(__file__).parents[1];sys.path.insert(0,str(ROOT))
import main as task
from psyflow import StimUnit
OUT=ROOT/'references/validation';OUT.mkdir(parents=True,exist_ok=True)
cfg=yaml.safe_load((ROOT/'config/config.yaml').read_text(encoding='utf8'))
cfg['timing'].update(ready_duration=1,tracking_duration=2,iti_duration=.2,retention_rest_duration=1)
cfg['task']['save_path']=str(ROOT/'outputs/native_visual')
cfg['task'].update(device_description='Win32 SetCursorPos automated diagnostic',mouse_hand='operator_automation',acceleration_setting='not_measured')
path=ROOT/'outputs/native_visual_config.yaml';path.parent.mkdir(exist_ok=True)
path.write_text(yaml.safe_dump(cfg,allow_unicode=True,sort_keys=False),encoding='utf8')
task.SubInfo.collect=lambda self:{'subject_id':137}
original_initialize=task.initialize_exp
state={'phase':'instruction','frame':0,'captured':set()}
def initialize(settings):
    win,kb=original_initialize(settings)
    win.winHandle.activate()
    original_flip=win.flip
    def flip(*args,**kwargs):
        state['frame']+=1
        # OS-generated pointer updates enter the normal PsychoPy event path;
        # no target-following sample is injected directly into capture/scoring.
        if state['phase']=='tracking':
            t=state['frame']/60
            x,y=win.winHandle.get_location();w,h=win.size
            dx=180*math.sin(t*2);dy=180*math.cos(t*2)
            ctypes.windll.user32.SetCursorPos(int(x+w/2+dx),int(y+h/2-dy))
        phase=state['phase']
        if phase not in state['captured'] and state['frame']>=5:
            win.getMovieFrame(buffer='back');win.movieFrames[-1].save(OUT/('native_'+phase+'.png'));win.movieFrames.clear();state['captured'].add(phase)
        return original_flip(*args,**kwargs)
    win.flip=flip
    return win,kb
task.initialize_exp=initialize
for method in ['show','capture_pointer_pursuit']:
    original=getattr(StimUnit,method)
    def wrapper(self,*args,_original=original,**kwargs):
        state.update(phase=self.label,frame=0)
        return _original(self,*args,**kwargs)
    setattr(StimUnit,method,wrapper)
def advance(self,**kwargs):
    state.update(phase=self.label,frame=0)
    return self.show(duration=.5)
StimUnit.wait_and_continue=advance
try:task.run(SimpleNamespace(mode='human',config_path=path))
except SystemExit as e:
    if e.code not in (0,None):raise
print('Captured actual native phases:',sorted(state['captured']))
