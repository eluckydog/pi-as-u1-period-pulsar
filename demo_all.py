"""
pi-as-u1-period-pulsar 完整演示
计算 10 个已知脉冲星的 5 个维度，对照已知数据验证。
"""

import json
import sys
import os
import math

# 添加 code/ 到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'code'))

import period
import period_derivative
import magnetic_field
import characteristic_age
import moment_of_inertia


# 常数
R = 1e6   # 半径（cm）
I0 = 1e45  # 惯性矩（g·cm²）
c = 3e10  # 光速（cm/s）


def calc_all(pulsar):
    """计算一个脉冲星的 5 个维度"""
    name = pulsar.get('name', pulsar['JName'])
    P = pulsar['P0_s']
    pdot = pulsar['Pdot_s_s']
    B_true = pulsar['B_12G'] * 1e12  # 转换为 G
    tau_true = pulsar['tau_yr']

    # 维度 1：周期 P
    f = period.calc_frequency(P)
    omega = period.calc_omega(P)
    P_calc = period.calc_period(omega)
    verify1, _ = period.verify(P_calc, omega)

    # 维度 2：周期导数 Ṗ
    B_calc = period_derivative.calc_pdot(P, B_true)
    # 注意：这里用 B_true 反算 Ṗ，应该和 pdot 一致

    # 维度 3：磁场 B
    B_calc2 = magnetic_field.calc_b_field(P, pdot)
    B12_calc = B_calc2 / 1e12

    # 维度 4：特征年龄 τ
    tau_calc = characteristic_age.calc_tau_years(P, pdot)

    # 维度 5：惯性矩 I
    M_msun = 1.4
    R_km = 10.0
    I_calc = moment_of_inertia.calc_I(M_msun, R_km)
    E_rot = moment_of_inertia.calc_rotational_energy(I_calc, P)

    # 输出
    print(f"\n{'='*60}")
    print(f"Pulsar: {name} ({pulsar['JName']})")
    print(f"{'='*60}")
    print(f"Dimension 1: Period")
    print(f"  P = {P:.6f} s")
    print(f"  f = {f:.2f} Hz")
    print(f"  Ω = {omega:.2f} rad/s")
    print(f"  Verify P = 2π/Ω: {'PASS' if verify1 else 'FAIL'}")

    print(f"\nDimension 2: Period Derivative")
    print(f"  Ṗ = {pdot:.2e} s/s")
    B_from_pdot = math.sqrt(3.0 * I0 * c**3 * P * pdot / (8.0 * math.pi**2 * R**6))
    print(f"  B (from Ṗ) = {B_from_pdot/1e12:.2f} × 10¹² G")

    print(f"\nDimension 3: Magnetic Field")
    print(f"  B (true) = {pulsar['B_12G']:.2f} × 10¹² G")
    print(f"  B (calc) = {B12_calc:.2f} × 10¹² G")
    diff_B = abs(B12_calc - pulsar['B_12G']) / pulsar['B_12G']
    print(f"  Diff = {diff_B*100:.1f}%")

    print(f"\nDimension 4: Characteristic Age")
    print(f"  τ (true) = {tau_true:.0f} yr")
    print(f"  τ (calc) = {tau_calc:.0f} yr")
    diff_tau = abs(tau_calc - tau_true) / tau_true
    print(f"  Diff = {diff_tau*100:.1f}%")

    print(f"\nDimension 5: Moment of Inertia")
    print(f"  I = {I_calc:.2e} g·cm²")
    print(f"  I = {I_calc/1e45:.2f} × 10⁴⁵ g·cm²")
    print(f"  E_rot = {E_rot:.2e} erg")

    return {
        'name': name,
        'P': P,
        'pdot': pdot,
        'B12_true': pulsar['B_12G'],
        'B12_calc': B12_calc,
        'tau_true': tau_true,
        'tau_calc': tau_calc,
        'I': I_calc,
        'E_rot': E_rot
    }


def main():
    # 读取验证数据
    with open(os.path.join(os.path.dirname(__file__), 'data', 'known_pulsars.json'), 'r', encoding='utf-8') as f:
        data = json.load(f)

    pulsars = data['pulsars']
    print(f"Loading {len(pulsars)} known pulsars...")
    print(f"Verifying 5 dimensions...\n")

    results = []
    for p in pulsars:
        r = calc_all(p)
        results.append(r)

    # 汇总
    print(f"\n{'='*60}")
    print("Summary: Verification Results")
    print(f"{'='*60}")
    for r in results:
        diff_B = abs(r['B12_calc'] - r['B12_true']) / r['B12_true']
        diff_tau = abs(r['tau_calc'] - r['tau_true']) / r['tau_true']
        print(f"{r['name']:20s} | B diff: {diff_B*100:5.1f}% | τ diff: {diff_tau*100:5.1f}%")


if __name__ == "__main__":
    main()
