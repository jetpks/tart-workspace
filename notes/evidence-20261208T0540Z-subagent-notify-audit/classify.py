#!/usr/bin/env python3
"""Audit subagent completion notifications in tart parent sessions.

For every async subagent spawn recorded in the parent session JSONL:
  * find the child's endedAt (status.json under ~/.tart/subagents/<id>/)
  * reconstruct the parent's busy state at endedAt from the transcript
  * find the first `subagent-notify` custom_message that mentions the run id
    after the launch, and what entry precedes it
Classify: LANDED_IDLE / LANDED_BUSY_* / NEVER_LANDED / STILL_RUNNING.
"""
import json, glob, os, re, sys, pickle, collections
from datetime import datetime, timezone

SESS_DIR = os.path.expanduser('~/.tart/sessions/--Users-eric-architect-spaces-20261127-pretty-website--')
SUB_DIR = os.path.expanduser('~/.tart/subagents')
RUN_RE = re.compile(r'\[(01a[0-9a-f-]{33})\]')

def ts_ms(s):
    dt = datetime.fromisoformat(s.replace('Z', '+00:00'))
    return int(dt.timestamp() * 1000)

def load_status(rid):
    p = os.path.join(SUB_DIR, rid, 'status.json')
    if not os.path.exists(p):
        return None
    try:
        return json.load(open(p))
    except Exception:
        return None

def load_file(f):
    out = []
    with open(f) as fh:
        for i, line in enumerate(fh):
            if not line.strip():
                continue
            try:
                d = json.loads(line)
            except Exception:
                continue
            d['_idx'] = i
            d['_ts'] = ts_ms(d['timestamp']) if d.get('timestamp') else None
            out.append(d)
    return out

def content_str(m):
    c = m.get('content')
    return c if isinstance(c, str) else json.dumps(c)

def busy_states(entries):
    """Return list of (ts, busy) sampled after each entry, in order."""
    states = []
    busy = False
    for d in entries:
        t = d.get('type')
        if t == 'message':
            m = d['message']; r = m.get('role')
            if r == 'user':
                busy = True
            elif r == 'assistant':
                busy = bool(m.get('tool_calls'))
            elif r == 'tool':
                busy = True  # model will be called again on the tool result
            # system: no change
        elif t == 'custom_message':
            busy = True  # a wake-open run starts here (or it rode a user message)
        elif t == 'compaction':
            pass  # no change
        states.append((d['_ts'], busy, d['_idx']))
    return states

def busy_at(states, t):
    b = False
    for ts, busy, _ in states:
        if ts is not None and ts <= t:
            b = busy
        else:
            break
    return b

def prev_entry(entries, idx):
    for d in reversed(entries):
        if d['_idx'] < idx:
            return d
    return None

def entry_kind(d):
    if d is None:
        return 'none'
    t = d.get('type')
    if t == 'message':
        m = d['message']; r = m.get('role')
        if r == 'assistant':
            return 'assistant_final' if not m.get('tool_calls') else 'assistant_toolcall'
        if r == 'tool':
            return 'tool'
        if r == 'user':
            c = content_str(m)
            return 'user_skill' if c.startswith('<skill') else 'user_human'
        return r
    if t == 'custom_message':
        return 'custom:' + str(d.get('customType'))
    return t

def main():
    launches = []
    for f in sorted(glob.glob(os.path.join(SESS_DIR, '*.jsonl'))):
        entries = load_file(f)
        sess_id = os.path.basename(f).split('_', 1)[1].replace('.jsonl', '')
        states = busy_states(entries)
        pending = {}
        notify_idx = []  # (idx, ts, run_ids_mentioned, content)
        for d in entries:
            if d.get('type') == 'custom_message' and d.get('customType') == 'subagent-notify':
                c = d.get('content') or ''
                ids = set(re.findall(r'01a[0-9a-f-]{33}', c))
                notify_idx.append((d['_idx'], d['_ts'], ids, c))
            if d.get('type') != 'message':
                continue
            m = d['message']; r = m.get('role')
            if r == 'assistant':
                for cid, tc in (m.get('tool_calls') or {}).items():
                    if tc.get('name') == 'subagent':
                        pending[cid] = (d['_ts'], tc.get('arguments') or {})
            elif r == 'tool' and m.get('tool_call_id') in pending:
                lts, args = pending.pop(m.get('tool_call_id'))
                c = content_str(m)
                mm = RUN_RE.search(c)
                rid = mm.group(1) if mm else None
                if rid and args.get('task'):
                    launches.append(dict(file=os.path.basename(f), sess_id=sess_id, launch_idx=d['_idx'],
                                         launch_ts=lts, run_id=rid, agent=args.get('agent'),
                                         model=args.get('model'), timeout=args.get('timeout_ms'),
                                         entries=entries, states=states, notify_idx=notify_idx))
    rows = []
    for L in launches:
        rid = L['run_id']
        st = load_status(rid) or {}
        ended = st.get('endedAt')
        started = st.get('startedAt')
        row = dict(L)
        del row['entries']; del row['states']; del row['notify_idx']
        row.update(state=st.get('state'), child_started=started, child_ended=ended,
                   child_session=st.get('sessionId'), timed_out=st.get('timedOut'),
                   parent_busy_at_end=None, landed_ts=None, land_kind=None, land_prev=None,
                   land_lag_s=None, same_notify_ids=None, cls=None, land_idx=None)
        if ended is None or st.get('state') == 'running':
            row['cls'] = 'STILL_RUNNING' if st.get('state') == 'running' else 'NO_ENDED'
            rows.append(row); continue
        row['parent_busy_at_end'] = busy_at(L['states'], ended)
        # first notify after launch mentioning rid
        hit = None
        for (idx, ts, ids, c) in L['notify_idx']:
            if idx > L['launch_idx'] and rid in ids:
                hit = (idx, ts, ids); break
        if hit is None:
            # maybe notify landed in a different session file (resumed session)
            row['cls'] = 'NEVER_LANDED'
            rows.append(row); continue
        idx, ts, ids = hit
        row['landed_ts'] = ts; row['land_idx'] = idx
        row['land_lag_s'] = round((ts - ended) / 1000, 1)
        row['same_notify_ids'] = sorted(ids)
        prev = prev_entry(L['entries'], idx)
        row['land_prev'] = entry_kind(prev)
        lag = row['land_lag_s']
        if not row['parent_busy_at_end'] and lag is not None and lag <= 5:
            row['cls'] = 'LANDED_IDLE'
        elif not row['parent_busy_at_end']:
            row['cls'] = 'LANDED_IDLE_LATE'
        else:
            pk = row['land_prev']
            if pk == 'user_human':
                row['cls'] = 'LANDED_BUSY_after_human'
            elif pk == 'custom:subagent-notify':
                row['cls'] = 'LANDED_BUSY_with_other_notify'
            elif pk in ('assistant_final',):
                row['cls'] = 'LANDED_BUSY_after_idle_gap'
            elif pk in ('assistant_toolcall', 'tool'):
                row['cls'] = 'LANDED_BUSY_inside_run'
            else:
                row['cls'] = 'LANDED_BUSY_other(' + str(pk) + ')'
        rows.append(row)
    pickle.dump(rows, open('/tmp/notify-audit-rows.pkl', 'wb'))
    # Summary
    c = collections.Counter(r['cls'] for r in rows)
    print(f"spawns analysed: {len(rows)}")
    for k, v in sorted(c.items()):
        print(f"  {v:4d}  {k}")
    print()
    # busy vs not
    bb = collections.Counter((r['parent_busy_at_end'], r['cls'].split('_')[0:2] and '_'.join(r['cls'].split('_')[:2])) for r in rows if r['cls'] != 'STILL_RUNNING')
    print("busy_at_end x landing:")
    for k, v in sorted(bb.items(), key=lambda x: str(x)):
        print(f"  {v:4d}  {k}")

if __name__ == '__main__':
    main()
