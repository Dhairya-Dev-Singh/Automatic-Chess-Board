"""Run using stock Python 3 from any directory. All distances in mm."""
from collections import Counter
from pathlib import Path
from struct import iter_unpack, unpack_from
from math import hypot
from zipfile import ZipFile
from csv import writer
root=Path(__file__).resolve().parents[1]
rows=[]
for p in sorted(root.glob('*/*.stl')):
    data=p.read_bytes()
    n=unpack_from('<I',data,80)[0]
    assert 84+50*n==len(data)
    edges=Counter()
    pts=set()
    for tri in iter_unpack('<12fH',data[84:]):
        a,b,c=tri[3:6],tri[6:9],tri[9:12]
        for u,v in [(a,b),(b,c),(c,a)]:
            pts.add(u)
            edges[tuple(sorted((u,v)))]+=1
    errors=sum(v!=2 for v in edges.values())
    dims=[round(max(ax)-min(ax),3) for ax in zip(*pts)]
    assert dims[0]<=300 and dims[1]<=320 and dims[2]<=320
    if p.parent.name=='Pieces':
        assert max(hypot(x,y) for x,y,z in pts)<=10.001
    if errors:print(p.name,errors,'nonpaired edges')
    rows.append([p.relative_to(root).as_posix(),*dims,n,errors])
assert len(rows)==37
with open(root/'Mesh-check.csv','w',newline='') as out:
    w=writer(out,lineterminator='\n')
    w.writerow(['STL','Width_mm','Depth_mm','Height_mm','Triangles','Nonpaired_edges'])
    w.writerows(rows)
for p in root.glob('*.f3d'):
    with ZipFile(p) as z:assert len(z.namelist()) > 0
assert all(row[-1]==0 for row in rows)
print('Verified',len(rows),'meshes and archive directories')
