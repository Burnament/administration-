"""Admin-owned fail-closed tournament intake; review records are attestations, not proof of legal rights."""
import hashlib
import json
import re
from importlib.resources import files


def policy():
    raw=files('burnament_admin').joinpath('tournament-rules.json').read_bytes()
    return json.loads(raw),hashlib.sha256(raw).hexdigest()


def validate_tournament(manifest,review):
    rules,digest=policy()
    entry=manifest.get('parameters',{}).get('tournament',{})
    if entry.get('ruleset_id')!=rules['ruleset_id'] or entry.get('rules_sha256')!=digest:
        raise ValueError('Submission must acknowledge the current pinned tournament rules')
    if entry.get('competition') not in rules['competitions']:
        raise ValueError('Unknown competition')
    # Launch status is explicit; a proposed policy cannot silently admit real entries.
    if rules['status']!='ratified':raise ValueError('Tournament rules are proposed; ratify before admitting ranked submissions')
    return validate_review(manifest,review,rules,digest)


def validate_review(manifest,review,rules,digest):
    expected=hashlib.sha256(json.dumps(manifest,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
    if (review.get('schema_version')!='1.0.0' or review.get('manifest_sha256')!=expected
            or review.get('rules_sha256')!=digest):raise ValueError('Review must bind the exact manifest and rules')
    decisions=review.get('decisions',[])
    if len(decisions)!=len(rules['required_review_scopes']) or {d.get('scope') for d in decisions}!=set(rules['required_review_scopes']):
        raise ValueError('Missing or repeated required review scope')
    for d in decisions:
        if (d.get('decision')!='approved' or not d.get('reviewer_role') or not d.get('evidence_reference')
                or not re.fullmatch(r'[0-9a-f]{64}',str(d.get('evidence_sha256',''))) or d['evidence_sha256']=='0'*64):
            raise ValueError('Each scope needs approved, attributable evidence')
    accounting=manifest['parameters'].get('accounting',{})
    if accounting.get('schema_version')!='1.0.0' or accounting.get('review_status')!='approved':
        raise ValueError('Tournament entry needs reviewed accounting')
    for key in ['parameters','data','compute']:
        if not isinstance(accounting.get(key),dict):raise ValueError('Missing accounting section')
    return dict(ruleset_id=rules['ruleset_id'],rules_sha256=digest,competition=manifest['parameters']['tournament']['competition'],
                review_sha256=hashlib.sha256(json.dumps(review,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest())
