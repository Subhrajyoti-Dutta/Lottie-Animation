"""Scripted QA checks for scenes.json (run from this folder): fast keyframed moves, and carried elements whose settings snap at a cut."""
import json
S=json.load(open('scenes.json')); T=json.load(open('narration/timing.json'))
P=[p for p in T['paragraphs'] if not p.get('heading')]
st={}
for i,p in enumerate(P): st.setdefault(p['scene'],[p['start'],p['end']])[1]=p['end']
order=[s['id'] for s in S]
for s in S:
    sid=s['id']; a,b=st.get(sid,[0,10]); L=max(1.0,b-a+1.5)
    for e in s['els']:
        for k in ('x','y','h','size'):
            v=e.get(k)
            if isinstance(v,list) and len(v)>1 and all(isinstance(q,list) for q in v):
                for (t0,v0),(t1,v1) in zip(v,v[1:]):
                    if isinstance(v0,(int,float)) and isinstance(v1,(int,float)):
                        dt=(t1-t0)*L; dv=abs(v1-v0)
                        if dv>30 and dt<0.35: print(sid,e.get('t'),e.get('who',e.get('name',e.get('s',''))),k,v0,'->',v1,'in %.2fs'%dt)

print('--- carry check ---')
import json
S=json.load(open('scenes.json'))
T=json.load(open('narration/timing.json'))
chap={}
for p in T['paragraphs']:
    if not p.get('heading'): chap.setdefault(p['scene'],p['chapter'])
GLIDE={'x','y','scale','at','until','opacity','enter','entrance','sfx','nokey','motion','rot','pose','expr','e','face','label','src','pts'}
def ident(e):
    if e.get('ident'): return e['ident']
    if e.get('t')=='char': return 'char:'+str(e.get('who') or e.get('c') or e.get('name'))
    return None
def first(v): return v[0][1] if isinstance(v,list) and v and isinstance(v[0],list) else v
def last(v): return v[-1][1] if isinstance(v,list) and v and isinstance(v[0],list) else v
for a,b in zip(S,S[1:]):
    if chap.get(a['id'])!=chap.get(b['id']): continue
    A={ident(e):e for e in a['els'] if ident(e)}
    for e in b['els']:
        i=ident(e)
        if i in A:
            o=A[i]
            for k in set(o)|set(e):
                if k in GLIDE: continue
                if last(o.get(k))!=first(e.get(k)):
                    print(f"{a['id']}>{b['id']} {i} {k}: {str(last(o.get(k)))[:30]} -> {str(first(e.get(k)))[:30]}")

print('--- text overlap check ---')
def box(e):
    lines = str(e.get('s', '')).split('\n'); sz = e.get('size', 72)
    w = max(len(l) for l in lines) * sz * 0.5; h = len(lines) * sz * 1.15
    x = e['x'] if isinstance(e['x'], (int, float)) else e['x'][0][1]
    y = e['y'] if isinstance(e['y'], (int, float)) else e['y'][0][1]
    return x - w / 2, y - h / 2, x + w / 2, y + h / 2
def span(e):
    a = e.get('at', 0); b = e.get('until', 1.0)
    return (a if isinstance(a, (int, float)) else 0), (b if isinstance(b, (int, float)) else 1)
for s in S:
    T_ = [e for e in s['els'] if e.get('t') == 'text']
    for i in range(len(T_)):
        for j in range(i + 1, len(T_)):
            a, b = T_[i], T_[j]
            (a0, a1), (b0, b1) = span(a), span(b)
            if min(a1, b1) - max(a0, b0) <= 0.01: continue
            A, B = box(a), box(b)
            if A[0] < B[2] and B[0] < A[2] and A[1] < B[3] and B[1] < A[3]:
                print(s['id'], repr(a['s'][:28]), '<>', repr(b['s'][:28]))
