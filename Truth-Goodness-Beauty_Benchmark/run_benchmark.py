# -*- coding: utf-8 -*-
"""
真善美基座 · 现场实跑判定器
纪律：人可以写文案，但不能写 PASS —— 本脚本的结论由实跑产生。
用法：python run_benchmark.py
退出码 0 为唯一验收判据。
"""
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
PKG = HERE.parent / "physics-assertions-512"

PATS = [r"断言脚本（(\d+) 项通过 / (\d+) 项失败）",
        r"断言：(\d+) 通过 / (\d+) 失败",
        r"断言脚本：(\d+) 通过 / (\d+) 失败",
        r"断言汇总：(\d+) 通过 / (\d+) 失败",
        r"断言\s*[:：]\s*(\d+)\s*通过"]


def main():
    print("SinoSFT · Truth-Goodness-Beauty Benchmark · 现场实跑判定")
    print("=" * 72)
    if not PKG.is_dir():
        print("BLOCKED: 未找到验证包目录 physics-assertions-512/")
        return 1
    scripts = sorted(PKG.glob("public_verify_*.py"))
    if not scripts:
        print("BLOCKED: 验证包内未找到 public_verify_*.py")
        return 1
    total, bad = 0, 0
    for p in scripts:
        r = subprocess.run([sys.executable, p.name], cwd=str(PKG),
                           capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        n = 0
        for pat in PATS:
            m = re.search(pat, r.stdout or "")
            if m:
                n = int(m.group(1))
                break
        total += n
        bad += 1 if (r.returncode != 0 or n == 0) else 0
        print("  %-46s exit=%d  %3d 项" % (p.name, r.returncode, n))
    print("-" * 72)
    print("脚本 %d 支 | 断言合计 %d 项 | 异常 %d 支" % (len(scripts), total, bad))
    print("结论: " + ("全部通过" if bad == 0 else "存在失败项，请逐支排查"))
    print("判定: 本次实跑退出码 %d" % (0 if bad == 0 else 1))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
