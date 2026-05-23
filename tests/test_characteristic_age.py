"""
测试脉冲星特征年龄计算（维度 4）
"""

import unittest
import sys
import os

# 添加 code/ 到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'code'))

import characteristic_age


class TestCharacteristicAge(unittest.TestCase):

    def test_calc_tau_years(self):
        """测试 calc_tau_years"""
        P = 0.033  # Crab 周期
        pdot = 4.2e-13  # Crab Ṗ
        tau_yr = characteristic_age.calc_tau_years(P, pdot)
        # Crab 特征年龄 ~ 1240 年
        self.assertGreater(tau_yr, 1000)
        self.assertLess(tau_yr, 1500)

    def test_calc_tau(self):
        """测试 calc_tau（秒）"""
        P = 0.033
        pdot = 4.2e-13
        tau_s = characteristic_age.calc_tau(P, pdot)
        # 1240 年 ≈ 3.91e10 秒
        self.assertGreater(tau_s, 3e10)
        self.assertLess(tau_s, 4e10)

    def test_tau_order_of_magnitude(self):
        """测试 τ 数量级"""
        # 年轻脉冲星：τ ~ 10³–10⁴ 年
        P = 0.1
        pdot = 1e-13
        tau_yr = characteristic_age.calc_tau_years(P, pdot)
        self.assertGreater(tau_yr, 1e3)
        self.assertLess(tau_yr, 1e5)

    def test_vela_pulsar(self):
        """测试 Vela 脉冲星"""
        P = 0.089  # Vela 周期
        pdot = 1.6e-13  # Vela Ṗ
        tau_yr = characteristic_age.calc_tau_years(P, pdot)
        # Vela 特征年龄 ~ 8813 年（计算值）
        # 先前文献值 ~ 11000 年，这里用计算值
        self.assertGreater(tau_yr, 8000)
        self.assertLess(tau_yr, 10000)

    def test_tau_true(self):
        """测试 calc_tau_true（考虑 P₀）"""
        P = 0.033
        pdot = 4.2e-13
        tau_true_s = characteristic_age.calc_tau_true(P, pdot, p0=0.0)
        tau_s = characteristic_age.calc_tau(P, pdot)
        # P₀=0 时，tau_true = tau
        self.assertAlmostEqual(tau_true_s, tau_s, places=6)


if __name__ == "__main__":
    unittest.main()
