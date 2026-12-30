"""Check the limits in the MC-ONE robot description without starting ROS."""

from pathlib import Path
import unittest
from xml.etree import ElementTree


class JointLimitsTest(unittest.TestCase):
    def test_revolute_limits_are_ordered(self):
        path = Path(__file__).resolve().parents[1] / "urdfs" / "mc_one.urdf"
        robot = ElementTree.parse(path)
        joints = robot.findall("./joint[@type='revolute']")
        self.assertTrue(joints, "Expected revolute joints in mc_one.urdf")
        for joint in joints:
            with self.subTest(joint=joint.attrib["name"]):
                limits = joint.find("limit")
                self.assertIsNotNone(limits)
                # Some mimic joints have equal endpoints.
                self.assertLessEqual(
                    float(limits.attrib["lower"]), float(limits.attrib["upper"])
                )
