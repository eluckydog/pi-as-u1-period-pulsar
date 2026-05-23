"""
测试脉冲星周期导数计算（维度 2）
"""

import unittest
import sys
import os
import math

# 添加 code/ 到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'code'))

import period_derivative


class TestPeriodDerivative(unittest.TestCase):

    def test_calc_pdot(self):
        """测试 calc_pdot"""
        P = 0.033  # Crab 周期
        B = 3.8e12  # Crab 磁场
        pdot = period_derivative.calc_pdot(P, B)
        # Crab 的 Ṗ ≈ 4.2e-13 s/s
        self.assertAlmostEqual(pdot, 4.2e-13, delta=1e-13)

    def test_calc_edot(self):
        """测试 calc_edot"""
        P = 0.033
        pdot = 4.2e-13
        edot = period_derivative.calc_edot(P, pdot)
        # Crab 的 Ė ≈ 4.5e38 erg/s
        self.assertGreater(edot, 1e38)
        self.assertLess(edot, 1e39)

    def test_calc_tau_years(self):
        """测试 calc_tau_years"""
        P = 0.033
        pdot = 4.2e-13
        tau_yr = period_derivative.calc_tau_years(P, pdot)
        # Crab 特征年龄 ~ 1240 年
        self.assertGreater(tau_yr, 1000)
        self.assertLess(tau_yr, 1500)

    def test_pdot_order_of_magnitude(self):
        """测试 Ṗ 数量级"""
        # 年轻脉冲星：Ṗ ~ 10^-13 to 10^-11 s/s
        P = 0.1
        B = 1e12
        pdot = period_derivative.calc_pdot(P, B)
        self.assertGreater(pdot, 1e-15)
        self.assertLess(pdot, 1e-10)

    def test_edot_positive(self):
        """测试能量损失率为正"""
        P = 0.033
        pdot = 4.2e-13
        edot = period_derivative.calc_edot(P, pdot)
        self.assertGreater(edot, 0)


if __name__ == "__main__":
    unittest.main()
