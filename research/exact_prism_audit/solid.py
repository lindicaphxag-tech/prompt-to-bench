"""Exact solid clearance under the embedded oriented closed mesh precondition.
No self-intersection/manifold certification is performed here.
"""
from fractions import Fraction as F
import numpy as np
from adaptive_prism import Prism


def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def exact_winding(triangles, point):
    """Signed intersection number of a generic positive ray. Point off surface.
    Degenerate faces are rejected; a ray hitting any edge/vertex is retried.
    A coplanar ray is also retried. Direction (1,k,k^2), k positive integer.
    """
    p=tuple(point)
    faces=[]
    for tri in triangles:
        a,b,c=[tuple(F(float(x)) for x in v) for v in tri]
        e,f=sub(b,a),sub(c,a);n=cross(e,f)
        if not any(n):raise ValueError('degenerate surface face')
        faces.append((sub(p,a),e,f,n))
    # At most two roots for each nonzero plane-direction polynomial.
    # Each face has one face plane and three edge planes; if p is on an
    # edge's supporting line, a hit on the edge requires a collinear ray.
    for k in range(1,8*len(faces)+2):
        d=(1,k,k*k); count=0; ambiguous=False
        for r,e,f,n in faces:
            h=cross(d,f);det=dot(e,h)
            if not det:
                if dot(n,r)==0:ambiguous=True;break
                continue
            u=dot(r,h)/det;q=cross(r,e);v=dot(d,q)/det;t=dot(f,q)/det
            if t<=0 or u<0 or v<0 or u+v>1:continue
            if u==0 or v==0 or u+v==1:ambiguous=True;break
            count+=1 if dot(n,d)>0 else -1
        if not ambiguous:return count,k
    raise ArithmeticError('no generic ray found; input/precondition requires review')


def solid_clearance(triangles, prism):
    """Return (clear, reason) under the documented embedded-surface contract."""
    t=np.asarray(triangles,dtype=float)
    if not len(t):raise ValueError('empty surface')
    if prism.batch(t).any():return False,'exact boundary intersection'
    p=tuple(sum(F(x) for x in axis)/len(prism.p) for axis in zip(*prism.p))+((F(prism.z0)+F(prism.z1))/2,)
    w,k=exact_winding(t,p)
    return w==0, f'exact signed ray winding={w}, k={k}'
