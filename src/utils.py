"""Task-specific descriptive summaries, not runtime sampling."""
def session_summary(rows, min_coverage=.95):
    phases={name:[r for r in rows if r['phase_name']==name] for name in ('acquisition','retention')}
    def change(a,b,key,invert=False):
        if min(a['coverage'],b['coverage'])<min_coverage or a[key] is None or b[key] is None:return None
        return (a[key]-b[key]) if invert else (b[key]-a[key])
    a,b=phases['acquisition'],phases['retention']
    if not a or not b:return dict(practice_gain=None,post_rest_change=None,rms_practice_gain=None,rms_post_rest_change=None)
    return dict(practice_gain=change(a[0],a[-1],'on_target_proportion'),post_rest_change=change(a[-1],b[0],'on_target_proportion'),
                rms_practice_gain=change(a[0],a[-1],'rms_error',True),rms_post_rest_change=change(a[-1],b[0],'rms_error',True))

def validate_settings(settings,allow_short=False):
    if settings.conditions != ['acquisition','retention'] or settings.total_blocks != 2 or settings.total_trials != (6 if allow_short else 8):
        raise ValueError('This protocol requires two ordered phases and four trials per phase')
    if settings.units != 'pix':raise ValueError('Pursuit uses software pixels')
