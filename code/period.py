"""
脉冲星周期计算（维度 1）
P = 2π/Ω
"""

import argparse
import math


def calc_period(omega):
    """计算周期 P（秒）"""
    return 2.0 * math.pi / omega

def calc_omega(period):
    """计算角速度 Ω（rad/s）"""
    return 2.0 * math.pi / period

def calc_frequency(period):
    """计算频率 f（Hz）"""
    return 1.0 / period

def verify(period, omega):
    """验证 P = 2π/Ω"""
    lhs = period
    rhs = 2.0 * math.pi / omega
    diff = abs(lhs - rhs) / lhs
    return diff < 1e-6, diff


def main():
    parser = argparse.ArgumentParser(description="脉冲星周期计算（维度 1）")
    parser.add_argument("--period", type=float, help="周期 P（秒）")
    parser.add_argument("--omega", type=float, help="角速度 Ω（rad/s）")
    parser.add_argument("--frequency", type=float, help="频率 f（Hz）")
    args = parser.parse_args()

    if args.period is not None:
        P = args.period
        omega = calc_omega(P)
        f = calc_frequency(P)
        print(f"Period P = {P:.6f} s")
        print(f"Angular velocity Ω = {omega:.6f} rad/s")
        print(f"Frequency f = {f:.6f} Hz")
        ok, diff = verify(P, omega)
        print(f"Verify P = 2π/Ω: {'PASS' if ok else 'FAIL'} (diff={diff:.2e})")

    elif args.omega is not None:
        omega = args.omega
        P = calc_period(omega)
        f = calc_frequency(P)
        print(f"Angular velocity Ω = {omega:.6f} rad/s")
        print(f"Period P = {P:.6f} s")
        print(f"Frequency f = {f:.6f} Hz")
        ok, diff = verify(P, omega)
        print(f"Verify P = 2π/Ω: {'PASS' if ok else 'FAIL'} (diff={diff:.2e})")

    elif args.frequency is not None:
        f = args.frequency
        P = 1.0 / f
        omega = calc_omega(P)
        print(f"Frequency f = {f:.6f} Hz")
        print(f"Period P = {P:.6f} s")
        print(f"Angular velocity Ω = {omega:.6f} rad/s")
        ok, diff = verify(P, omega)
        print(f"Verify P = 2π/Ω: {'PASS' if ok else 'FAIL'} (diff={diff:.2e})")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
