"""Full evaluate() replay: fixed clearance, vary only to_model."""
import itertools
import json
import math
from pathlib import Path
from unittest.mock import patch
import sys
import numpy as np
import trimesh

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "bench"))
import checks

V = np.array([[-.8125,-1.,1.8125],[1.375,-.5,-.875],[-2.8125,7.5,-4.6875],[-1.,-1.,-1.]])
FACES = np.array([[1,2,0],[3,1,0],[2,3,0],[3,2,1]])
TRANSFORMS = [(a,m) for m in (False,True) for a in (0,90,180,270)]
M = np.array([[[1,0],[0,1]],[[0,-1],[1,0]],[[-1,0],[0,-1]],[[0,1],[-1,0]]])

def baseline(pts, angle, mirror, dc):
    q = np.atleast_2d(np.asarray(pts, float))[:, :2] - np.asarray(dc, float)
    a = -math.radians(angle)
    c, s = math.cos(a), math.sin(a)
    p = np.stack([c*q[:,0]-s*q[:,1], s*q[:,0]+c*q[:,1]], axis=1)
    if mirror:
        p[:,0] = -p[:,0]
    return p

def exact(q,a,m):
    return (q@M[a//90])*([-1,1] if m else [1,1])

def fixture(dx,dy,angle,mirror,delta):
    q = np.array([[dx,dy],[dx+1,dy],[dx+1,dy+1],[dx,dy+1]],float)
    v = V.copy()
    v[:,:2] = exact(v[:,:2]+[dx,dy],angle,mirror)
    v[:,2] += 8+delta
    pieces = [trimesh.Trimesh(vertices=v,faces=FACES[:,::-1] if mirror else FACES,process=False)]
    for a,m in TRANSFORMS:
        if (a,m)==(angle,mirror):
            continue
        c = exact(q.mean(axis=0),a,m)
        b = trimesh.creation.box(extents=[.25,.25,.25])
        b.apply_translation([*c,8.5])
        pieces.append(b)
    for x,y in itertools.product((-64,64),repeat=2):
        b = trimesh.creation.box(extents=[1,1,1])
        b.apply_translation([x,y,.5])
        pieces.append(b)
    mesh = trimesh.util.concatenate(pieces)
    assert mesh.is_volume and len(mesh.split())==12
    assert np.all(mesh.bounds[0,:2]+mesh.bounds[1,:2]==0) and mesh.bounds[0,2]==0
    return mesh

def run():
    rows=[]
    for dx,dy in [(-25,-30),(-24,-30),(-23,-30),(-21,-15)]:
        task={"id":"synthetic-symmetry-audit","checks":[{"watertight":True},{"bodies":12},
              {"prism_clearance":{"z":[8,9],"rectangles":[{"center":[dx+.5,dy+.5],"size":[1,1]}]}}]}
        ref={"design_center":[0,0]}
        for a,m in TRANSFORMS:
            for kind,delta,want in [('contact',0,False),('gap',-1/64,True),('penetration',1/64,False)]:
                mesh=fixture(dx,dy,a,m,delta)
                with patch.object(checks,"to_model",baseline):
                    b=checks.evaluate(mesh,task,ref)
                c=checks.evaluate(mesh,task,ref)
                for result in (b,c):
                    assert result["n"]==3
                    assert all(x["ok"] for x in result["items"] if not x["check"].startswith("prism_clearance"))
                    assert not any(x["msg"].startswith("error:") for x in result["items"])
                assert c["passed"]==want,(dx,dy,a,m,kind,c)
                rows.append(dict(dx=dx,dy=dy,angle=a,mirror=m,kind=kind,expected=want,old=b,new=c))
    counts={}
    for row in rows:
        t=counts.setdefault(row["kind"],dict(n=0,old_errors=0,new_errors=0))
        t["n"]+=1
        t["old_errors"]+=row["old"]["passed"]!=row["expected"]
        t["new_errors"]+=row["new"]["passed"]!=row["expected"]
    assert counts["contact"]["old_errors"]>0, counts
    assert sum(r["new_errors"] for r in counts.values())==0,counts
    assert counts["gap"]["old_errors"]==counts["penetration"]["old_errors"]==0,counts
    Path("scorer_invariance_results.json").write_text(json.dumps(dict(counts=counts,rows=rows),indent=2)+"\n")
    print(json.dumps(counts,indent=2))

if __name__=="__main__":
    run()
