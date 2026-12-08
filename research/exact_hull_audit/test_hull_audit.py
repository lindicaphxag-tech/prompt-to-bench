"""Independent differential validation of exact convex-ring recognition."""
import itertools
import unittest
import numpy as np
from adaptive_prism import Prism, _validate_polygon
from prior_adaptive import Prism as PriorPrism, _validate_polygon as prior_validate


def verdict(fn,p):
    try:return True,fn(p)
    except ValueError:return False,None


class HullAudit(unittest.TestCase):
    def test_all_orders(self):
        sets=[[(0.,0.),(2.,0.),(2.,2.),(0.,2.),(1.,0.),(2.,1.)],
              [(0.,0.),(2.,0.),(2.,2.),(0.,2.),(1.,1.),(1.,0.)],
              [(float(i),0.) for i in range(6)],
              [(0.,0.),(1.,0.),(2.,0.),(2.,2.),(1.,2.),(0.,2.)]]
        for pts in sets:
            for p in itertools.permutations(pts):
                p=list(p);self.assertEqual(verdict(_validate_polygon,p),verdict(prior_validate,p),p)
    def test_random_rings(self):
        rng=np.random.default_rng(20261208)
        for _ in range(3000):
            q=np.unique(rng.integers(-12,13,(8,2)),axis=0).astype(float)
            rng.shuffle(q);p=list(map(tuple,q))
            self.assertEqual(verdict(_validate_polygon,p),verdict(prior_validate,p),p)
    def test_differential_decisions(self):
        rng=np.random.default_rng(8122026)
        for n in (4,8,32,128):
            p=[tuple(x) for x in np.stack([np.cos(np.arange(n)*2*np.pi/n),np.sin(np.arange(n)*2*np.pi/n)],axis=1)]
            for q in (p,p[::-1]):
                t=rng.uniform(-2,2,(1000,3,3))
                a=Prism(q,-1,1);b=PriorPrism(q,-1,1)
                np.testing.assert_array_equal(a.batch(t),b.batch(t))
                np.testing.assert_array_equal(a.batch(t),[a.exact(x) for x in t])
    def test_empty_and_disjoint(self):
        p=Prism([(0,0),(1,0),(1,1),(0,1)],0,1)
        for t in (np.empty((0,3,3)),np.full((5,3,3),2.)):
            result,stats=p.batch(t,return_stats=True)
            self.assertFalse(result.any());self.assertEqual(stats['aabb_reject'],len(t));self.assertEqual(stats['exact_fallback'],0)

if __name__=='__main__':unittest.main()
