"""
脉冲星周期导数计算（维度 2）
Ṗ = 8π² R⁶ B² / (3 I c³ P²)
"""

import argparse
import math


# 常数
R = 1e6  # 半径（cm），10 km
I = 1e45  # 惯性矩（g·cm²）
c = 3e10  # 光速（cm/s）


def calc_pdot(period, b_field):
    """计算周期导数 Ṗ（s/s）
    公式：Ṗ = 8π² R⁶ B² / (3 I c³ P)
    """
    numerator = 8.0 * math.pi**2 * R**6 * b_field**2
    denominator = 3.0 * I * c**3 * period
    return numerator / denominator

def calc_edot(period, pdot):
    """计算能量损失率 Ė（erg/s）
    公式：Ė = 4π² I Ṗ / P³
    """
    return 4.0 * math.pi**2 * I * abs(pdot) / (period**3)

def calc_tau(period, pdot):
    """计算特征年龄 τ（秒）"""
    return period / (2.0 * pdot)

def calc_tau_years(period, pdot):
    """计算特征年龄 τ（年）"""
    tau_s = calc_tau(period, pdot)
    return tau_s / (365.25 * 24 * 3600)


def main():
    parser = argparse.ArgumentParser(description="脉冲星周期导数计算（维度 2）")
    parser.add_argument("--period", type=float, required=True, help="周期 P（秒）")
    parser.add_argument("--b-field", type=float, required=True, help="磁场 B（G）")
    args = parser.parse_args()

    P = args.period
    B = args.b_field

    # 计算
    pdot = calc_pdot(P, B)
    edot = calc_edot(P, pdot)
    tau_yr = calc_tau_years(P, pdot)

    # 输出
    print(f"Period P = {P:.6f} s")
    print(f"Magnetic field B = {B:.2e} G")
    print(f"Period derivative Ṗ = {pdot:.2e} s/s")
    print(f"Energy loss rate Ė = {edot:.2e} erg/s")
    print(f"Characteristic age τ = {tau_yr:.0f} yr")

    # 验证：Ṗ 数量级
    # Crab: P=0.033s, B=3.8e12 G → Ṗ ≈ 4.2e-13 s/s
    print(f"\nVerification:")
    print(f"  Ṗ should be ~ 10^-13 to 10^-15 s/s for normal pulsars")
    print(f"  Your Ṗ = {pdot:.2e} s/s")


if __name__ == "__main__":
    main()
