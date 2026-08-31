from psyflow.sim.contracts import Action

class ScriptedResponder:
    def start_session(self,session,rng):self.index=0;self.rng=rng
    def on_feedback(self,feedback):pass
    def end_session(self):pass
    def act(self,observation):
        keys=list(observation.valid_keys)
        if 'pursuit' in keys:
            profile=('accurate','offtarget','omission')[self.index%3];self.index+=1
            return Action(key='pursuit',rt_s=.05,meta={'pursuit_profile':profile})
        return Action(key='space' if 'space' in keys else (keys[0] if keys else None),rt_s=.05 if keys else None)

class TaskSamplerResponder(ScriptedResponder):
    def __init__(self,profile='mixed'):self.profile=profile
    def act(self,observation):
        if 'pursuit' in observation.valid_keys:
            profile=self.rng.choice(['accurate','offtarget','omission'])
            return Action(key='pursuit',rt_s=.05,meta={'pursuit_profile':profile})
        return super().act(observation)
