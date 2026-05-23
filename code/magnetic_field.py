"""
脉冲星磁场强度计算（维度 3）
B = sqrt(3 I c³ P Ṗ / (8π² R⁶))
"""

import argparse
import math


# 常数
R = 1e6   # 半径（cm），10 km
I = 1e45  # 惯性矩（g·cm²）
c = 3e10  # 光速（cm/s）


def calc_b_field(period, pdot):
    """计算磁场强度 B（G）"""
    numerator = 3.0 * I * c**3 * period * pdot
    denominator = 8.0 * math.pi**2 * R**6
    return math.sqrt(numerator / denominator)

def calc_edot_from_b(period, b_field):
    """通过 B 计算能量损失率 Ė（erg/s）
    公式：Ė = 32π⁴ B² R⁶ / (3 c³ P⁴)
    """
    numerator = 32.0 * math.pi**4 * b_field**2 * R**6
    denominator = 3.0 * c**3 * period**4
    return numerator / denominator


def main():
    parser = argparse.ArgumentParser(description="脉冲星磁场强度计算（维度 3）")
    parser.add_argument("--period", type=float, required=True, help="周期 P（秒）")
    parser.add_argument("--pdot", type=float, required=True, help="周期导数 Ṗ（s/s）")
    args = parser.parse_args()

    P = args.period
    pdot = args.pdot

    # 计算
    B = calc_b_field(P, pdot)
    B_12 = B / 1e12  # 转换为 10¹² G
    edot = calc_edot_from_b(P, B)

    # 输出
    print(f"Period P = {P:.6f} s")
    print(f"Period derivative Ṗ = {pdot:.2e} s/s")
    print(f"Magnetic field B = {B:.2e} G")
    print(f"Magnetic field B = {B_12:.2f} × 10¹² G")
    print(f"Energy loss rate Ė = {edot:.2e} erg/s")

    # 验证：B 数量级
    # Crab: B ≈ 3.8×10¹² G
    print(f"\nVerification:")
    print(f"  Young pulsars: B ~ 10¹²–10¹³ G")
    print(f"  Middle-aged: B ~ 10¹¹–10¹² G")
    print(f"  Old/ms pulsars: B ~ 10⁸–10⁹ G")
    print(f"  Your B = {B_12:.2f} × 10¹² G")


if __name__ == "__main__":
    main()
