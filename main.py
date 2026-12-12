from contextlib import nullcontext
from pathlib import Path
import json
import pandas as pd
from psychopy import core
from psyflow import (BlockUnit,StimBank,StimUnit,SubInfo,TaskSettings,context_from_config,initialize_exp,
                     initialize_triggers,load_config,parse_task_run_options,runtime_context,set_trial_context)
from src.run_trial import run_trial
from src.utils import session_summary,validate_settings

MODES=('human','qa','sim')
DEFAULT_CONFIG_BY_MODE={'human':'config/config.yaml','qa':'config/config_qa.yaml','sim':'config/config_scripted_sim.yaml'}

def run(options):
    root=Path(__file__).resolve().parent
    cfg=load_config(str(options.config_path))
    ctx=context_from_config(task_dir=root,config=cfg,mode=options.mode) if options.mode in ('qa','sim') else None
    with runtime_context(ctx) if ctx else nullcontext():
        subject={'subject_id':137} if ctx else SubInfo(cfg['subform_config']).collect()
        settings=TaskSettings.from_dict(cfg['task_config']);settings.add_subinfo(subject);validate_settings(settings,cfg['stim_config'],allow_short=bool(ctx))
        settings.run_mode=options.mode
        if ctx:
            ctx.output_dir.mkdir(parents=True,exist_ok=True)
            settings.save_path=str(ctx.output_dir)
            settings.res_file=str(ctx.output_dir/('qa_trace.csv' if options.mode=='qa' else 'sim_trace.csv'))
            settings.log_file=str(ctx.output_dir/'psychopy.log');settings.json_file=str(ctx.output_dir/'settings.json')
        settings.triggers=cfg['trigger_config']
        triggers=initialize_triggers(mock=True) if ctx else initialize_triggers(cfg)
        win,kb=initialize_exp(settings)
        win.mouseVisible=True
        stim_bank=StimBank(win,cfg['stim_config']).preload_all()
        settings.save_to_json()
        rows=[]
        try:
            triggers.send(settings.triggers['experiment_start'])
            StimUnit('instruction',win,kb,runtime=triggers).add_stim(stim_bank.get('instruction')).wait_and_continue(keys=[settings.continue_key])
            for block_idx,phase in enumerate(settings.conditions):
                block=BlockUnit(phase,block_idx,settings,window=win,keyboard=kb,n_trials=settings.trials_per_block)
                block.generate_conditions(condition_labels=[phase],weights=[1],order='sequential')
                def execute(win,kb,settings,condition):
                    return run_trial(win,kb,settings,condition,stim_bank,triggers,len(block.results)+1,phase)
                try:
                    block.run_trial(execute)
                finally:
                    block.to_dict(rows)
                    # Preserve completed rows even if a later trial is aborted,
                    # and persist the acquisition battery before its long rest.
                    Path(settings.res_file).parent.mkdir(parents=True,exist_ok=True)
                    pd.DataFrame(rows).to_csv(settings.res_file,index=False)
                if phase=='acquisition':
                    rest=StimUnit('retention_rest',win,kb,runtime=triggers).add_stim(stim_bank.get('retention_rest'))
                    set_trial_context(rest,trial_id=rows[-1]['trial_id'],phase='retention_rest',deadline_s=settings.retention_rest_duration,valid_keys=[],block_id=phase,condition_id=phase,stim_id='retention_rest')
                    rest.show(duration=settings.retention_rest_duration,onset_trigger=settings.triggers['rest']).to_dict(rows[-1])
                Path(settings.res_file).parent.mkdir(parents=True,exist_ok=True)
                pd.DataFrame(rows).to_csv(settings.res_file,index=False)
            summary=session_summary(rows,settings.summary_min_coverage,settings.trials_per_block)
            for row in rows:row.update(summary)
            pd.DataFrame(rows).to_csv(settings.res_file,index=False)
            Path(settings.res_file).with_suffix('.summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False),encoding='utf8')
            StimUnit('good_bye',win,kb,runtime=triggers).add_stim(stim_bank.get('good_bye')).wait_and_continue(keys=[settings.continue_key])
            triggers.send(settings.triggers['experiment_end'])
        finally:
            triggers.close();win.close()
        core.quit()

def main():
    run(parse_task_run_options(task_root=Path(__file__).resolve().parent,description='Pursuit Rotor',default_config_by_mode=DEFAULT_CONFIG_BY_MODE,modes=MODES))

if __name__=='__main__':main()
