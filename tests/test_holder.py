"""Measure the published meshes independently of the construction functions."""
import unittest

import numpy as np
import trimesh

from catalogue import ROOT, records


class SwitchHolderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        (cls.folder,part), = records()
        cls.d = part["oobb_details"]
        cls.plate = trimesh.load_mesh(cls.folder/"part_1/3dpr.stl")
        cls.rail = trimesh.load_mesh(cls.folder/"part_2/3dpr.stl")

    def test_strap_clearance(self):
        # Probe the printed rail from the gap, with Z zero on its broad outer face.
        h = self.rail.bounds[1,2]
        underside = self.rail.ray.intersects_location([[0,0,h]],[[0,0,-1]])[0]
        self.assertAlmostEqual(h-underside[:,2].max(),23.25,places=3)
        side = self.rail.ray.intersects_location([[0,0,h-2]],[[1,0,0]])[0]
        self.assertAlmostEqual(2*side[:,0].min(),127.25,places=3)
        self.assertGreater(h-underside[:,2].max(),23)
        self.assertAlmostEqual(underside[:,2].max(),3.75,places=3)

    def test_fitting_envelope(self):
        self.assertEqual(self.d["device_mm"],[127,66.5,23])
        self.assertEqual(self.d["port_count"],8)
        self.assertEqual(self.d["model"],"TP-Link LS1008G")
        self.assertEqual(self.d["legacy_clear_height"],22.75)
        self.assertLess(self.d["legacy_clear_height"],self.d["device_mm"][2])
        self.assertEqual(self.d["clear_height"]-self.d["legacy_clear_height"],.5)

    def test_mating_holes(self):
        section = self.plate.section([0,0,1],[0,0,.9])
        def centres(width):
            return sorted(tuple(np.round((p.min(axis=0)+p.max(axis=0))[:2]/2,2))
                          for p in section.discrete if np.isclose(np.ptp(p[:,0]),width,atol=.001))
        self.assertEqual(centres(4.25),[(x,y) for x in (-67.5,67.5) for y in (-30,30)])
        self.assertEqual(centres(6.924),[(x,y) for x in (-67.5,67.5) for y in (-15,7.5)])
        self.assertEqual(centres(6.5),[(-67.5,22.5),(67.5,22.5)])
        rail = self.rail.section([0,0,1],[0,0,1])
        self.assertEqual(sorted(round(float((p[:,0].max()+p[:,0].min())/2),2) for p in rail.discrete
                                if np.isclose(np.ptp(p[:,0]),6)),[-67.5,67.5])

    def test_all_pieces_sit_on_bed(self):
        pieces = trimesh.load_mesh(self.folder/"3dpr.stl").split()
        self.assertEqual(len(pieces),3)
        ranges = []
        for mesh in pieces:
            self.assertTrue(mesh.is_volume)
            self.assertAlmostEqual(mesh.bounds[0,2],0,places=5)
            ranges.append(mesh.bounds[:,1])
        ranges.sort(key=lambda pair:pair[0])
        for before,after in zip(ranges,ranges[1:]):
            self.assertGreaterEqual(after[0]-before[1],9.99)
        self.assertEqual((self.folder/"part_2/3dpr.scad").read_bytes(),(self.folder/"part_3/3dpr.scad").read_bytes())


if __name__ == "__main__":
    unittest.main()
