"""
脉冲星惯性矩计算（维度 5）
I = (2/5) M R²
转动动能 E_rot = (1/2) I Ω² = 2π² I / P²
"""

import argparse
import math


# 常数
M_sun = 1.989e33  # 太阳质量（g）
R_default = 1e6   # 默认半径（cm），10 km
I_default = 1e45   # 默认惯性矩（g·cm²）


def calc_I(mass_msun, radius_km):
    """计算惯性矩 I（g·cm²）"""
    M = mass_msun * M_sun  # 转换为 g
    R = radius_km * 1e5   # 转换为 cm（1 km = 1e5 cm）
    I = (2.0 / 5.0) * M * R**2
    return I

def calc_rotational_energy(I, period):
    """计算转动动能 E_rot（erg）"""
    omega = 2.0 * math.pi / period
    E_rot = 0.5 * I * omega**2
    return E_rot

def calc_edot_from_I(I, period, pdot):
    """计算自旋减慢功率 Ė（erg/s）
    公式：Ė = 4π² I |Ṗ| / P³
    """
    return 4.0 * math.pi**2 * I * abs(pdot) / (period**3)


def main():
    parser = argparse.ArgumentParser(description="脉冲星惯性矩计算（维度 5）")
    parser.add_argument("--mass", type=float, default=1.4, help="质量（M☉，默认 1.4）")
    parser.add_argument("--radius", type=float, default=10.0, help="半径（km，默认 10）")
    parser.add_argument("--period", type=float, help="周期 P（秒，可选，用于计算 E_rot）")
    parser.add_argument("--pdot", type=float, help="周期导数 Ṗ（s/s，可选，用于计算 Ė）")
    args = parser.parse_args()

    M = args.mass
    R = args.radius
    P = args.period
    pdot = args.pdot

    # 计算 I
    I = calc_I(M, R)
    I_45 = I / 1e45  # 转换为 10⁴⁵ g·cm²

    # 输出
    print(f"Mass M = {M:.1f} M☉")
    print(f"Radius R = {R:.1f} km")
    print(f"Moment of inertia I = {I:.2e} g·cm²")
    print(f"                         = {I_45:.2f} × 10⁴⁵ g·cm²")

    if P is not None:
        E_rot = calc_rotational_energy(I, P)
        print(f"\nPeriod P = {P:.6f} s")
        print(f"Rotational energy E_rot = {E_rot:.2e} erg")

        # 验证：E_rot = 2π² I / P²
        E_rot_verify = 2.0 * math.pi**2 * I / (P**2)
        diff = abs(E_rot - E_rot_verify) / E_rot
        print(f"Verify E_rot = 2π² I / P²: {'PASS' if diff < 1e-6 else 'FAIL'} (diff={diff:.2e})")

    if P is not None and pdot is not None:
        edot = calc_edot_from_I(I, P, pdot)
        print(f"\nPeriod derivative Ṗ = {pdot:.2e} s/s")
        print(f"Spin-down power Ė = {edot:.2e} erg/s")

    # 验证：I 数量级
    print(f"\nVerification:")
    print(f"  Typical I ~ 10⁴⁵ g·cm² for neutron stars")
    print(f"  Your I = {I_45:.2f} × 10⁴⁵ g·cm²")


if __name__ == "__main__":
    main()
