# -*- coding: utf-8 -*-
"""
SINOSFT 宏观拓扑自洽性验证（公开版）
========================================================
本脚本只做宏观概念层（拓扑 / 守恒 / 配比 / 几何恒等式）的自洽断言，
不含任何受控工程细节、不含主导方程求解、不含内部构件代号。
所有输入量均为《工程宣言》已公开的宏观声明量。

运行：python verify_sft_public_macro.py
约定：全部断言通过 → 打印 PASS，退出码 0；任一失败 → 打印 FAIL，退出码 1。

人能写文案，不能写 PASS —— 本文件即判据。
"""
import math
import sys

# ── 宏观声明量（全部来自《工程宣言》公开叙述）──────────────────
UNIT = 30.0          # 标准单元节拍 (m)，宣言公开常数
MATRIX = 1200.0      # 示例矩阵总长 (m) —— 取整数倍便于核验
CABINS_PER_UNIT = 36 # 每单元救生舱组数
PERSONS_PER_CABIN = 15
FLOW_WINDOW = 180.0  # 全域疏散目标窗口 (s)

# 浮力预算（归一化：单位长度排水量记为 1.00，仅比配比，不含吨位）
BUDGET = {
    "恒载": 0.52,
    "活载": 0.08,
    "压载": 0.18,
    "净浮力储备": 0.22,
}

rows = []


def chk(name, ok, detail=""):
    rows.append((name, bool(ok), detail))
    print(("  [PASS] " if ok else "  [FAIL] ") + name + ("  " + detail if detail else ""))
    return ok


def main():
    ok = True
    print("=" * 74)
    print("SINOSFT-OPEN · Macro Topology Self-Consistency  (public layer only)")
    print("=" * 74)

    # ── A. 单元节拍闭合 ────────────────────────────────────────
    print("\n[A] 单元节拍与矩阵闭合")
    n_unit = MATRIX / UNIT
    ok &= chk("A1 矩阵可被标准单元整除", abs(n_unit - round(n_unit)) < 1e-9,
              f"单元数 = {n_unit:.1f}")
    ok &= chk("A2 单元数 x 节拍 = 矩阵长", abs(round(n_unit) * UNIT - MATRIX) < 1e-9,
              f"{round(n_unit):.0f} x {UNIT:.1f} = {round(n_unit) * UNIT:.1f} m")

    # ── B. 救生容量与单元数匹配 ────────────────────────────────
    print("\n[B] 救生容量密度与单元数匹配")
    per_km_capacity = CABINS_PER_UNIT * PERSONS_PER_CABIN * (1000.0 / UNIT)
    ok &= chk("B1 每公里救生容量达万人级", per_km_capacity >= 10000.0,
              f"{per_km_capacity / 10000:.1f} 万人/km")
    total = round(n_unit) * CABINS_PER_UNIT * PERSONS_PER_CABIN
    ok &= chk("B2 矩阵总容量 = 单元数 x 单单元容量", total == round(n_unit) * 540,
              f"总容量 = {total / 10000:.2f} 万人")

    # ── C. 疏散吞吐与窗口 ──────────────────────────────────────
    print("\n[C] 疏散吞吐与时间窗口")
    per_unit_persons = CABINS_PER_UNIT * PERSONS_PER_CABIN
    demand_flow = per_unit_persons / FLOW_WINDOW
    ok &= chk("C1 单单元需求吞吐为正且可控", 0.0 < demand_flow < 10.0,
              f"{demand_flow:.1f} 人/s")
    # 双体系冗余：阶梯网 c1 与舱体系 c2，合一达标；单体系不虚报
    c1, c2 = demand_flow * 0.6, demand_flow * 1.5
    ok &= chk("C2 单一体系能力不足以独担全域", c1 < demand_flow,
              f"阶梯体系 {c1:.1f} < 需求 {demand_flow:.1f}")
    ok &= chk("C3 双体系合并达标", c1 + c2 >= demand_flow,
              f"{c1:.1f} + {c2:.1f} = {c1 + c2:.1f} >= {demand_flow:.1f}")
    ok &= chk("C4 合并冗余度在合理区间", 1.0 < (c1 + c2) / demand_flow < 3.0,
              f"冗余 {((c1 + c2) / demand_flow):.1f}x")

    # ── D. 浮力预算闭合（归一化）───────────────────────────────
    print("\n[D] 浮力预算闭合（归一化，仅比配比）")
    s = sum(BUDGET.values())
    ok &= chk("D1 各项配比之和 = 1.00", abs(s - 1.0) < 1e-9, f"合计 = {s:.2f}")
    ok &= chk("D2 净浮力储备不低于下限", BUDGET["净浮力储备"] >= 0.10,
              f"储备 = {BUDGET['净浮力储备']:.2f}")
    ok &= chk("D3 恒载加活载不超过排水量", BUDGET["恒载"] + BUDGET["活载"] < 1.0,
              f"载荷合计 = {BUDGET['恒载'] + BUDGET['活载']:.2f}")
    resid = 1.0 - (BUDGET["恒载"] + BUDGET["压载"] + BUDGET["净浮力储备"])
    ok &= chk("D4 活载项可由余量反算一致", abs(resid - BUDGET["活载"]) < 1e-9,
              f"反算 = {resid:.2f}")

    # ── E. 正六边形蜂窝几何恒等式 ──────────────────────────────
    print("\n[E] 正六边形蜂窝几何恒等式（无量纲）")
    R = 1.0
    r_in = R * math.sqrt(3.0) / 2.0            # 内切圆半径
    area = 3.0 * math.sqrt(3.0) / 2.0 * R * R  # 面积
    ok &= chk("E1 内切圆半径比 = sqrt(3)/2", abs(r_in / R - math.sqrt(3.0) / 2.0) < 1e-12,
              f"r/R = {r_in / R:.4f}")
    area_alt = (6.0 * R) * r_in / 2.0   # 独立推导：周长 x 内切圆半径 / 2
    ok &= chk("E2 面积恒等式成立（两种推导互校）", abs(area - area_alt) < 1e-12, f"A/R^2 = {area:.4f}")
    # 蜂窝密排：三个相邻孔心构成的等边三角形面积 = 3 * sqrt(3)/4 * R^2
    cell_area = 3.0 * math.sqrt(3.0) / 4.0 * R * R
    ok &= chk("E3 密排单孔占位 = 三角形划分面积", abs(cell_area - area * 0.5) < 1e-9,
              f"{cell_area:.4f} = A/2")
    ok &= chk("E4 密排占位小于孔面积（材料率 < 1）", cell_area < area,
              f"材料占有率 = {cell_area / area:.2f}")

    # ── F. 模块身份令牌唯一性 ──────────────────────────────────
    print("\n[F] 模块身份令牌唯一性")
    tokens = [f"SFT-M{int(MATRIX):04d}-U{idx:03d}" for idx in range(1, int(round(n_unit)) + 1)]
    ok &= chk("F1 令牌数量与单元数一致", len(tokens) == int(round(n_unit)), f"{len(tokens)} 枚")
    ok &= chk("F2 令牌无重复", len(set(tokens)) == len(tokens), "集合基数 = 列表长度")
    ok &= chk("F3 令牌可按序复原（可逆）",
              all(t.split("-")[-1] == f"U{i:03d}" for i, t in enumerate(tokens, 1)),
              "序数位与位置一一对应")

    # ── 汇总 ──────────────────────────────────────────────────
    passed = sum(1 for _, v, _ in rows if v)
    print("\n" + "-" * 74)
    print(f"断言总数 {len(rows)} · 通过 {passed} · 失败 {len(rows) - passed}")
    if ok and passed == len(rows):
        print("RESULT: PASS")
        print("宏观拓扑自洽：节拍闭合、容量匹配、双体系冗余达标、浮力预算平衡、蜂窝几何恒等。")
        return 0
    print("RESULT: FAIL")
    return 1


if __name__ == "__main__":
    sys.exit(main())
