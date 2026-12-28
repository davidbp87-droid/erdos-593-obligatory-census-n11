#!/usr/bin/env python3
"""Independent Python recount (n<=8) + negative controls + table checks.
Criterion (Li arXiv:2606.24882 / Petkov): after deleting isolated
points, linear, every edge-node of Levi graph incident with a bridge,
every Berge cycle even. Isolated points do not affect the tests."""
import itertools, json, math, os, sys
from collections import Counter, deque

def criterion(n, edges):
    edges=[tuple(e) for e in edges]
    for a,b in itertools.combinations(edges,2):
        if len(set(a)&set(b))>1: return False  # not linear
    m=len(edges); N=n+m
    adj=[[] for _ in range(N)]
    for e,t in enumerate(edges):
        for v in t:
            adj[n+e].append(v); adj[v].append(n+e)
    # bridges by deletion + BFS
    for e in range(m):
        en=n+e; ok=False
        for v in adj[en]:
            seen={en}; dq=deque([en])
            while dq:
                u=dq.popleft()
                for w in adj[u]:
                    if {u,w}=={en,v}: continue
                    if w not in seen: seen.add(w); dq.append(w)
            if v not in seen: ok=True
        if not ok: return False
    # Berge cycles: simple cycles of Levi graph, length %4==0
    # (cycle length = 2 * number of hyperedges in the Berge cycle)
    def dfs(s,u,path,inpath):
        for w in adj[u]:
            if w==s and len(path)>=4:
                if len(path)%4: return False
            elif w>s and w not in inpath:
                inpath.add(w); path.append(w)
                if not dfs(s,w,path,inpath): return False
                path.pop(); inpath.discard(w)
        return True
    for s in range(N):
        if not dfs(s,s,[s],{s}): return False
    return True

def census(n):
    tri=list(itertools.combinations(range(n),3))
    cnt=Counter()
    def rec(start,used,chosen):
        cnt[len(chosen)]+=1
        for t in range(start,len(tri)):
            pairs={tuple(sorted(p)) for p in itertools.combinations(tri[t],2)}
            if pairs&used: continue
            chosen.append(tri[t])
            if criterion(n,chosen): rec(t+1,used|pairs,chosen)
            chosen.pop()
    rec(0,set(),[])
    return cnt

def controls():
    # positive: empty, single, two disjoint, Berge 4-cycle (square expansion)
    assert criterion(6,[])
    assert criterion(3,[(0,1,2)])
    assert criterion(6,[(0,1,2),(3,4,5)])
    # 4-cycle of bipartite graph C4 expanded: points 0,1,2,3 + privates 4..7
    assert criterion(8,[(0,1,4),(1,2,5),(2,3,6),(3,0,7)])
    # negative: pair shared (nonlinear)
    assert not criterion(4,[(0,1,2),(0,1,3)])
    # negative: Berge triangle (odd)
    assert not criterion(6,[(0,1,3),(1,2,4),(2,0,5)])
    # negative: Fano plane (no bridges / odd cycles)
    fano=[(0,1,3),(1,2,4),(2,3,5),(3,4,6),(4,5,0),(5,6,1),(6,0,2)]
    assert not criterion(7,fano)
    # negative: K4 expansion (odd Berge cycles, no bridge)
    assert not criterion(10,[(0,1,4),(0,2,5),(0,3,6),(1,2,7),(1,3,8),(2,3,9)])
    # mutation: square expansion + a triple sharing a pair must fail
    assert not criterion(8,[(0,1,4),(1,2,5),(2,3,6),(3,0,7),(0,1,2)])
    print("controls PASS")

def main():
    if "--selftest" in sys.argv:
        controls(); return
    here=os.path.dirname(os.path.abspath(__file__))
    claimed=json.load(open(os.path.join(here,"..","data","claimed.json")))
    for n in range(0,9):
        c=census(n); tot=sum(c.values())
        exp=claimed["totals"][str(n)]
        assert tot==exp,(n,tot,exp)
        assert {str(k):v for k,v in sorted(c.items())}==claimed["by_m"][str(n)],(n,c)
        print(f"python census n={n} total={tot} OK")
    # support/binomial consistency for the full table n<=11:
    # a(n) = sum_s C(n,s) b(s), b(s)=systems with support exactly s
    # on a fixed s-set; b from support distribution at each n must agree.
    b={}
    for ns,sup in claimed["by_support"].items():
        n=int(ns)
        for ss,count in sup.items():
            s=int(ss)
            assert count%math.comb(n,s)==0,(n,s,count)
            val=count//math.comb(n,s)
            if s in b: assert b[s]==val,(s,b[s],val)
            b[s]=val
    for ns,tot in claimed["totals"].items():
        n=int(ns)
        assert sum(math.comb(n,s)*b.get(s,0) for s in range(n+1))==tot,(n,tot)
    print("support/binomial consistency PASS", {s:b[s] for s in sorted(b)})
    controls()
    print("verify.py PASS")
if __name__=="__main__":
    main()
