"""Strict structured output: model selects evidence; Python renders facts."""
import json
from pydantic import BaseModel, ConfigDict
from typing import Literal

Action = Literal['verify_capacity','verify_registry','verify_property','verify_presence','verify_network','human_review']
class ModelDraft(BaseModel):
    model_config = ConfigDict(extra='forbid', strict=True)
    priority_ids: list[str]
    actions: list[Action]

ACTIONS = {'verify_capacity':'Reconcile licensed capacity with verified usable activity area.', 'verify_registry':'Verify registry status against authoritative records.', 'verify_property':'Obtain missing activity-area data.', 'verify_presence':'Verify public presence using authoritative sources.', 'verify_network':'Review shared addresses and establish actual relationships.', 'human_review':'Require human review before operational action.'}
AGENTS = dict(zip(list(ACTIONS)[:-1], ['Capacity Agent','Registry Agent','Property Agent','Presence Agent','Network Agent']))

def validate_and_render(raw, summary):
    allowed_ids = {r['id'] for r in summary['priority_sample'] if r['score']>0}
    allowed_actions = {'human_review'} | {a for a,g in AGENTS.items() if summary['evidence_counts'].get(g,0)>0}
    try:
        draft = ModelDraft.model_validate_json(raw)
        if len(draft.priority_ids)!=len(set(draft.priority_ids)) or not set(draft.priority_ids)<=allowed_ids: raise ValueError('Invalid or duplicate case references')
        if len(draft.actions)!=len(set(draft.actions)) or not set(draft.actions)<=allowed_actions: raise ValueError('Unsupported or duplicate action')
        if 'human_review' not in draft.actions: raise ValueError('Human review required')
        if allowed_ids and not draft.priority_ids: raise ValueError('Missing priority cases')
        ids, actions = draft.priority_ids, draft.actions
        status='passed'; reason=None
    except (ValueError, TypeError) as exc:
        ids=sorted(allowed_ids); actions=sorted(allowed_actions); status='fallback'; reason=type(exc).__name__
        if hasattr(exc, 'errors'):
            reason += ': ' + ', '.join(str(e['type']) for e in exc.errors(include_input=False, include_context=False, include_url=False))
        elif type(exc) is ValueError:
            reason += ': ' + str(exc)
    lines=['# Operational Risk Report','',f"Providers analyzed: {summary['providers']}", '## Risk distribution']
    lines += [f"- {k}: {summary['risk_distribution'].get(k,0)}" for k in ('Low','Medium','High')]
    lines += ['','## Evidence counts']+[f'- {k}: {v}' for k,v in sorted(summary['evidence_counts'].items())]
    lines += ['',f"Missing activity area: {summary['missing_activity_area']}",'## Selected priority cases']
    for r in summary['priority_sample']:
        if r['id'] in ids:
            lines += [f"- {r['id']}: {r['risk']} priority, score {r['score']}"]+[f"  - {e['finding']}" for e in r['evidence']]
    lines += ['', '## Recommended actions']+[f'- {ACTIONS[a]}' for a in actions]
    lines += ['', '## Limitations','Synthetic data only. Scores are review priorities, not fraud probabilities. Evidence counts are not coverage metrics. Human validation is required.']
    return '\n'.join(lines), {'status':status,'reason':reason,'method':'schema_and_evidence_allowlist','numeric_facts':'deterministic','human_review_required':True}
