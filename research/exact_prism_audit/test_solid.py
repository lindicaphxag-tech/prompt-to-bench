import unittest
from fractions import Fraction as F
import numpy as np
import trimesh
from adaptive_prism import Prism
from solid import solid_clearance,exact_winding

class TestSolid(unittest.TestCase):
    def test_boxes(self):
        for shift in [0.,2.**40]:
            m=trimesh.creation.box(extents=[4,4,4]);m.apply_translation([shift]*3)
            for x,want in [(0,False),(1.8,False),(4,True)]:
                p=Prism([(shift+x-.25,shift-.25),(shift+x+.25,shift-.25),(shift+x+.25,shift+.25),(shift+x-.25,shift+.25)],shift-.25,shift+.25)
                self.assertEqual(solid_clearance(m.triangles,p)[0],want)
    def test_nested_cavity(self):
        outer=trimesh.creation.box(extents=[4]*3);inner=trimesh.creation.box(extents=[2]*3);inner.invert()
        m=trimesh.util.concatenate([outer,inner]);p=Prism([(-.25,-.25),(.25,-.25),(.25,.25),(-.25,.25)],-.25,.25)
        self.assertTrue(solid_clearance(m.triangles,p)[0]); self.assertFalse(solid_clearance(outer.triangles,p)[0])
    def test_orientation_reversal(self):
        m=trimesh.creation.box();p=(F(0),)*3; a,k=exact_winding(m.triangles,p);b,l=exact_winding(m.triangles[:,::-1],p);self.assertEqual(abs(a),1);self.assertEqual(a,-b)
    def test_ray_retry(self):
        m=trimesh.creation.box();a,k=exact_winding(m.triangles,(F(0),)*3);self.assertGreater(k,1);self.assertEqual(a,1)
    def test_analytic_grid(self):
        m=trimesh.creation.box(extents=[2]*3)
        for x in np.arange(-1.5,1.51,.5):
            for y in np.arange(-1.5,1.51,.5):
                p=Prism([(x-.1,y-.1),(x+.1,y-.1),(x+.1,y+.1),(x-.1,y+.1)],-.1,.1)
                self.assertEqual(solid_clearance(m.triangles,p)[0],abs(x)>1.1 or abs(y)>1.1)
if __name__=='__main__':unittest.main(verbosity=2)
