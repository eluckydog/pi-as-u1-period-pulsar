"""
测试脉冲星磁场强度计算（维度 3）
"""

import unittest
import sys
import os
import math

# 添加 code/ 到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'code'))

import magnetic_field


class TestMagneticField(unittest.TestCase):

    def test_calc_b_field(self):
        """测试 calc_b_field"""
        P = 0.033  # Crab 周期
        pdot = 4.2e-13  # Crab Ṗ
        B = magnetic_field.calc_b_field(P, pdot)
        # Crab 的 B ≈ 3.8×10¹² G
        self.assertGreater(B, 1e12)
        self.assertLess(B, 1e13)

    def test_calc_edot_from_b(self):
        """测试 calc_edot_from_b"""
        P = 0.033
        B = 3.8e12
        edot = magnetic_field.calc_edot_from_b(P, B)
        # Crab 的 Ė ≈ 4.5×10³⁸ erg/s
        self.assertGreater(edot, 1e38)
        self.assertLess(edot, 1e39)

    def test_b_field_order_of_magnitude(self):
        """测试 B 数量级"""
        # 年轻脉冲星：B ~ 10¹²–10¹³ G
        P = 0.1
        pdot = 1e-13
        B = magnetic_field.calc_b_field(P, pdot)
        B_12 = B / 1e12
        self.assertGreater(B_12, 0.1)
        self.assertLess(B_12, 100)

    def test_edot_positive(self):
        """测试能量损失率为正"""
        P = 0.033
        B = 3.8e12
        edot = magnetic_field.calc_edot_from_b(P, B)
        self.assertGreater(edot, 0)

    def test_crab_pulsar(self):
        """测试 Crab 脉冲星"""
        P = 0.0333924123
        pdot = 4.21e-13
        B = magnetic_field.calc_b_field(P, pdot)
        B_12 = B / 1e12
        # Crab 的 B ≈ 3.8×10¹² G
        self.assertAlmostEqual(B_12, 3.8, delta=1.0)


if __name__ == "__main__":
    unittest.main()
