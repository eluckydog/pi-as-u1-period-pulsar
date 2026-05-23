"""
测试脉冲星惯性矩计算（维度 5）
"""

import unittest
import sys
import os
import math

# 添加 code/ 到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'code'))

import moment_of_inertia


class TestMomentOfInertia(unittest.TestCase):

    def test_calc_I(self):
        """测试 calc_I"""
        M = 1.4  # M☉
        R = 10.0  # km
        I = moment_of_inertia.calc_I(M, R)
        # 典型值 ~ 10⁴⁵ g·cm²
        self.assertGreater(I, 1e44)
        self.assertLess(I, 1e46)

    def test_calc_rotational_energy(self):
        """测试 calc_rotational_energy"""
        I = 1e45  # g·cm²
        P = 0.033  # Crab 周期
        E_rot = moment_of_inertia.calc_rotational_energy(I, P)
        # 验证：E_rot = 2π² I / P²
        E_verify = 2.0 * math.pi**2 * I / (P**2)
        diff = abs(E_rot - E_verify) / E_rot
        self.assertLess(diff, 1e-6)

    def test_calc_edot_from_I(self):
        """测试 calc_edot_from_I"""
        I = 1e45
        P = 0.033
        pdot = 4.2e-13
        edot = moment_of_inertia.calc_edot_from_I(I, P, pdot)
        # Crab 的 Ė ≈ 4.5×10³⁸ erg/s
        self.assertGreater(edot, 1e38)
        self.assertLess(edot, 1e39)

    def test_I_order_of_magnitude(self):
        """测试 I 数量级"""
        M = 1.4
        R = 10.0
        I = moment_of_inertia.calc_I(M, R)
        I_45 = I / 1e45
        # 典型值 ~ 1.0 × 10⁴⁵ g·cm²
        self.assertGreater(I_45, 0.5)
        self.assertLess(I_45, 2.0)

    def test_crab_pulsar(self):
        """测试 Crab 脉冲星"""
        M = 1.4
        R = 10.0
        I = moment_of_inertia.calc_I(M, R)
        P = 0.0333924123
        E_rot = moment_of_inertia.calc_rotational_energy(I, P)
        # Crab 转动动能 ~ 2×10⁴⁹ erg
        self.assertGreater(E_rot, 1e49)
        self.assertLess(E_rot, 1e50)


if __name__ == "__main__":
    unittest.main()
