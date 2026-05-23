"""
测试脉冲星周期计算（维度 1）
"""

import unittest
import math
import sys
import os

# 添加 code/ 到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'code'))

import period


class TestPeriod(unittest.TestCase):

    def test_calc_period(self):
        """测试 calc_period"""
        omega = 2.0 * math.pi  # 2π rad/s
        P = period.calc_period(omega)
        self.assertAlmostEqual(P, 1.0, places=6)

    def test_calc_omega(self):
        """测试 calc_omega"""
        P = 1.0  # 1 秒
        omega = period.calc_omega(P)
        self.assertAlmostEqual(omega, 2.0 * math.pi, places=6)

    def test_calc_frequency(self):
        """测试 calc_frequency"""
        P = 1.0  # 1 秒
        f = period.calc_frequency(P)
        self.assertAlmostEqual(f, 1.0, places=6)

    def test_verify_pass(self):
        """测试验证通过"""
        P = 1.0
        omega = 2.0 * math.pi
        ok, diff = period.verify(P, omega)
        self.assertTrue(ok)
        self.assertLess(diff, 1e-6)

    def test_verify_fail(self):
        """测试验证失败"""
        P = 1.0
        omega = math.pi  # 错误值
        ok, diff = period.verify(P, omega)
        self.assertFalse(ok)
        self.assertGreater(diff, 1e-6)

    def test_crab_pulsar(self):
        """测试 Crab 脉冲星"""
        P = 0.0333924123
        omega = period.calc_omega(P)
        f = period.calc_frequency(P)
        self.assertAlmostEqual(f, 1.0 / P, places=6)
        ok, _ = period.verify(P, omega)
        self.assertTrue(ok)


if __name__ == "__main__":
    unittest.main()
