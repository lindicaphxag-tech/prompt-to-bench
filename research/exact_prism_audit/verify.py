import itertools
import numpy as np
from fractions import Fraction as F
from adaptive_prism import Prism

# Independently enumerate vertices of the rational feasible set.
def oracle(t,p,z0,z1):
    t=[list(map(lambda x:F(float(x)),v)) for v in t]; p=[tuple(F(float(x)) for x in v) for v in p]; z0,z1=F(float(z0)),F(float(z1))
    if sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1]))<0:p.reverse()
    values=[[v[2]-z0 for v in t],[z1-v[2] for v in t]]
    for a,b in zip(p,p[1:]+p[:1]):
        values.append([(b[0]-a[0])*(v[1]-a[1])-(b[1]-a[1])*(v[0]-a[0]) for v in t])
    planes=[(F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(-1),F(-1),F(1))]+[(v[1]-v[0],v[2]-v[0],v[0]) for v in values]
    for (a,b,c),(d,e,f) in itertools.combinations(planes,2):
        det=a*e-b*d
        if det:
            u=(b*f-c*e)/det;v=(c*d-a*f)/det
            if all(x*u+y*v+w>=0 for x,y,w in planes):return True
    return False

if __name__=='__main__':
    rng=np.random.default_rng(20261209)
    n=2000
    for regime in ['regular','near_face','translated','convex','mostly_disjoint','all_crossing']:
        z0,z1=0.,1.; p=[(0.,0.),(1.,0.),(1.,1.),(0.,1.)]
        if regime=='regular': t=rng.integers(-8,9,(n,3,3))/4
        elif regime=='near_face':
            t=rng.integers(-8,9,(n,3,3))/4;t[:,:,0]=1.+rng.integers(-8,9,(n,3))*np.spacing(1.);t[:,:,1]=rng.integers(1,4,(n,3))/4
        elif regime=='translated':
            o=float(2**40);e=np.spacing(o);t=o+rng.integers(-8,9,(n,3,3))*e;z0,z1=o,o+4*e;p=[(o,o),(o+4*e,o),(o+4*e,o+4*e),(o,o+4*e)]
        elif regime=='convex':
            p=[(0.,0.),(2.,0.),(3.,1.),(2.,3.),(0.,2.)];t=rng.integers(-8,13,(n,3,3))/4
        elif regime=='mostly_disjoint': t=rng.uniform(-50,50,(n,3,3));t[:,:,0]+=rng.choice([-100,100],(n,1))
        else: t=np.tile(np.array([[-1.,.4,.5],[2.,.4,.5],[-1.,.6,.5]]),(n,1,1))
        a=Prism(p,z0,z1)
        truth=[oracle(x,p,z0,z1) for x in t]
        assert [a.exact(x) for x in t]==truth
        assert a.batch(t).tolist()==truth
        print(regime,n,'agreement')
