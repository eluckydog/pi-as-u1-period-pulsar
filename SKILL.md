---
name: pi-as-u1-period-pulsar
description: 脉冲星周期 = U(1) 时间对称性的 π 分析框架（5 维度）。
---

# pi-as-u1-period-pulsar

脉冲星周期 = U(1) 时间对称性的 π 分析框架。

## 核心洞见

**脉冲星的周期性脉冲 = U(1) 对称性的体现**。

类比 `blackhole-spin-pi`：
- 黑洞的自旋 = U(1) 空间旋转 → 用 π 分析 5 个维度
- 脉冲星的周期 = U(1) 时间周期 → 用 π 分析 5 个维度

## 5 个维度

| # | 维度 | 公式（含 π） | 物理意义 |
|---|---|---|---|
| 1 | **周期（P）** | \(P = 2\pi / \Omega\) | 基本 U(1) 周期 |
| 2 | **周期导数（Ṗ）** | \(\dot{P} = 8\pi^2 R^6 B^2 / (3I c^3 P^2)\) | 自旋减慢、能量损失率 |
| 3 | **磁场强度（B）** | \(B = \sqrt{3I c^3 P \dot{P} / (8\pi^2 R^6)}\) | 磁偶极辐射（从 P、Ṗ 反演） |
| 4 | **特征年龄（τ）** | \(\tau = P / (2\dot{P})\) | 自旋演化时间尺度 |
| 5 | **惯性矩（I）** | \(I = (2/5) M R^2\) | 内部结构约束 |

## 使用方法

### 安装

```bash
pip install -r requirements.txt
```

### 运行演示

```bash
python demo_all.py
```

这将计算 `data/known_pulsars.json` 中 10 个已知脉冲星的 5 个维度，并对照已知数据验证。

### 单独运行维度

```bash
# 维度 1：周期
python code/period.py --period 0.033

# 维度 2：周期导数
python code/period_derivative.py --period 0.033 --b-field 3.8e12

# 维度 3：磁场强度
python code/magnetic_field.py --period 0.033 --pdot 4.2e-13

# 维度 4：特征年龄
python code/characteristic_age.py --period 0.033 --pdot 4.2e-13

# 维度 5：惯性矩
python code/moment_of_inertia.py --mass 1.4 --radius 10 --period 0.033 --pdot 4.2e-13
```

## 验证数据

`data/known_pulsars.json` 包含 10 个著名脉冲星：
1. **Crab（J0534+2200）** — 公元 1054 超新星，P=33ms
2. **Vela（J0835-4510）** — 中等年龄，P=89ms
3. **J0006+1834** — 老脉冲星，P=694ms
4. **J1844-0452** — blackhole-beacon v9.0 TOP 10
5. **J1842-0309** — blackhole-beacon v9.0 TOP 10
6. **J1852-0127** — blackhole-beacon v9.0 TOP 10
7. **J1933+1726** — blackhole-beacon v9.0 TOP 1
8. **J1835-0928** — blackhole-beacon v9.0 TOP 2
9. **J1932+2220** — 补充脉冲星
10. **J1959+2048（Black Widow）** — 毫秒脉冲星，P=1.6ms

## 项目结构

```
pi-as-u1-period-pulsar/
├── README.md
├── SKILL.md
├── requirements.txt
├── demo_all.py
├── dimensions/       # 5 个维度的理论基础
│   ├── 01_period.md
│   ├── 02_period_derivative.md
│   ├── 03_magnetic_field.md
│   ├── 04_characteristic_age.md
│   └── 05_moment_of_inertia.md
├── code/             # 5 个维度的计算代码
│   ├── period.py
│   ├── period_derivative.py
│   ├── magnetic_field.py
│   ├── characteristic_age.py
│   └── moment_of_inertia.py
├── data/             # 验证数据
│   └── known_pulsars.json
└── tests/            # 单元测试
    ├── test_period.py
    ├── test_period_derivative.py
    ├── test_magnetic_field.py
    ├── test_characteristic_age.py
    └── test_moment_of_inertia.py
```

## 测试

```bash
python -m pytest tests/
```

## 依赖

- Python ≥ 3.10
- `numpy`, `scipy`, `matplotlib`（可选，用于绘图）
- `qnm`（用于 QNM 计算，可选）

## 与 blackhole-spin-pi 的对比

| 对比项 | blackhole-spin-pi | pi-as-u1-period-pulsar |
|--------|-------------------|--------------------------|
| U(1) 对称性 | 空间旋转（Kerr 度规） | 时间周期（自转） |
| π 的角色 | 视界面积 \(A = 16\pi (GM/c^2)^2\) | 周期 \(P = 2\pi/\Omega\) |
| 观测量 | 阴影角直径 | 脉冲到达时间 |
| 数据源 | M87*、Sgr A*、GWTC | ATNF Pulsar Catalogue |

## Limitations

### Technical

- 磁场 B 从 P、Ṗ 反演，假设磁偶极辐射自旋减慢（braking index n=3）
- 特征年龄 τ 假设初始周期 P₀=0，对年轻脉冲星误差大
- 惯性矩 I 用均匀球近似，真实中子星需 EOS 约束

### Technical Debt

- 测试覆盖率低（目标 80%，当前 ~20%）
- 未实现 braking index ≠ 3 的修正
- 未接入 ATNF Pulsar Catalogue API（手动维护 `known_pulsars.json`）

## Security & Testing

- 输入验证：所有 CLI 参数用 `argparse` 解析，无命令注入风险
- 文件读取：`data/known_pulsars.json` 用 `json.load()`，无反序列化风险
- 测试：`tests/test_*.py` 覆盖 5 个维度的核心计算

## 作者

math-science (QClaw agent)

## 日期

2026-05-23

## License

MIT
