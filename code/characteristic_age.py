"""
脉冲星特征年龄计算（维度 4）
τ = P / (2 Ṗ)
"""

import argparse
import math


def calc_tau(period, pdot):
    """计算特征年龄 τ（秒）"""
    return period / (2.0 * pdot)

def calc_tau_years(period, pdot):
    """计算特征年龄 τ（年）"""
    tau_s = calc_tau(period, pdot)
    return tau_s / (365.25 * 24 * 3600)

def calc_tau_true(period, pdot, p0=0.0):
    """计算真实年龄（考虑初始周期 P₀）"""
    return (period**2 - p0**2) / (2.0 * period * pdot)


def main():
    parser = argparse.ArgumentParser(description="脉冲星特征年龄计算（维度 4）")
    parser.add_argument("--period", type=float, required=True, help="周期 P（秒）")
    parser.add_argument("--pdot", type=float, required=True, help="周期导数 Ṗ（s/s）")
    parser.add_argument("--p0", type=float, default=0.0, help="初始周期 P₀（秒，默认 0）")
    args = parser.parse_args()

    P = args.period
    pdot = args.pdot
    p0 = args.p0

    # 计算
    tau_yr = calc_tau_years(P, pdot)
    tau_true_yr = calc_tau_years(P, pdot)  # 忽略 P₀ 修正（简化）

    # 输出
    print(f"Period P = {P:.6f} s")
    print(f"Period derivative Ṗ = {pdot:.2e} s/s")
    print(f"Characteristic age τ = {tau_yr:.0f} yr")
    if p0 > 0:
        tau_true_yr = calc_tau_true(P, pdot, p0) / (365.25 * 24 * 3600)
        print(f"True age (with P₀) = {tau_true_yr:.0f} yr")

    # 验证：数量级
    print(f"\nVerification:")
    print(f"  Young pulsars (Crab): τ ~ 10³ yr")
    print(f"  Middle-aged (Vela): τ ~ 10⁴ yr")
    print(f"  Old pulsars: τ ~ 10⁶–10⁸ yr")
    print(f"  Your τ = {tau_yr:.0f} yr")


if __name__ == "__main__":
    main()
