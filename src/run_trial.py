from .utils import device_metadata_complete
from psyflow import StimUnit, next_trial_id, set_trial_context

METRICS=('on_target_duration','on_target_proportion','observed_on_target_proportion','rms_error','coverage',
         'observed_duration','missing_duration','max_gap','sample_count','synthetic_input','actual_elapsed')

def run_trial(win,kb,settings,condition,stim_bank,trigger_runtime,trial_ordinal,block_id):
    row=dict(subject_id=int(settings.subject_id),run_mode=settings.run_mode,
             trial_id=next_trial_id(),condition=condition,phase_name=condition,trial_ordinal=trial_ordinal,
             protocol_version=settings.protocol_version,device_description=settings.device_description,
             mouse_hand=settings.mouse_hand,acceleration_setting=settings.acceleration_setting,
             device_metadata_complete=device_metadata_complete(settings))
    target=stim_bank.get('target');target.pos=(0,settings.orbit_radius)
    ready=StimUnit('ready',win,kb,runtime=trigger_runtime).add_stim(stim_bank.get('ring')).add_stim(target).add_stim(stim_bank.get('ready_'+condition))
    set_trial_context(ready,trial_id=row['trial_id'],phase='ready',deadline_s=settings.ready_duration,valid_keys=[],block_id=block_id,condition_id=condition,stim_id='ring+target+ready')
    ready.show(duration=settings.ready_duration,onset_trigger=settings.triggers['ready']).to_dict(row)
    tracking=StimUnit('tracking',win,kb,runtime=trigger_runtime).add_stim(stim_bank.get('ring')).add_stim(stim_bank.get('tracking_label'))
    set_trial_context(tracking,trial_id=row['trial_id'],phase='tracking',deadline_s=settings.tracking_duration,valid_keys=['pursuit'],block_id=block_id,condition_id=condition,stim_id='ring+moving_target+cursor',task_factors={'phase_name':condition,'trial_ordinal':trial_ordinal})
    tracking.capture_pointer_pursuit(target=target,cursor=stim_bank.get('cursor'),orbit_radius=settings.orbit_radius,
        target_radius=settings.target_radius,rotations_per_second=settings.rotations_per_second,duration=settings.tracking_duration,
        max_gap_s=settings.max_gap_s,onset_trigger=settings.triggers[condition+'_onset'],offset_trigger=settings.triggers[condition+'_offset']).to_dict(row)
    row.update({key:tracking.get_state(key) for key in METRICS})
    if trial_ordinal<settings.trials_per_block:
        rest=StimUnit('iti',win,kb,runtime=trigger_runtime).add_stim(stim_bank.get('iti'))
        set_trial_context(rest,trial_id=row['trial_id'],phase='iti',deadline_s=settings.iti_duration,valid_keys=[],block_id=block_id,condition_id=condition,stim_id='iti')
        rest.show(duration=settings.iti_duration,onset_trigger=settings.triggers['rest']).to_dict(row)
    return row
