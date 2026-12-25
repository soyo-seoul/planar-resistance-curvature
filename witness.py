"""Octahedron with four edges incident to the north pole subdivided once."""
from itertools import combinations
V=set(range(10)) # north=0 south=1 rim=2..5 subdivisions=6..9
edges=[edge for i in range(4) for edge in [(0,i+6),(i+6,i+2),(i+2,1),(i+2,2+(i+1)%4)]]
adj={v:{y for x,y in edges+[(b,a) for a,b in edges] if x==v} for v in V}
assert len(set(tuple(sorted(e)) for e in edges))==16
assert len(adj[0])==4 and all(len(adj[v])==2 for v in adj[0])
def components(S):
 rem=V-set(S);c=0
 while rem:
  c+=1
  stack=[rem.pop()]
  while stack:
   new=adj[stack.pop()] & rem
   stack.extend(new);rem-=new
 return c
assert components([])==1
for k in range(1,11):
 counts=[components(S) for S in combinations(V,k)]
 print(k,len(counts),max(counts))
 assert max(counts)<=k
