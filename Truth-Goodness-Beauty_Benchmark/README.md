<!-- SINOSFT TGB BENCHMARK:BEGIN -->

# Truth-Goodness-Beauty Benchmark · 真善美开源验证基座

> **本目录不是宣传页，是三样东西各自独立取证的现场。**
> 真、善、美三项**分别成立、互不代偿**，不合并为单一分数。

<div align="center">

### ★ 最高价值观 · 中英双语并排

| 中文（逐字定稿） | English (verbatim) |
|:--|:--|
| **格物、致知、静心、诚意、修身、齐家；**<br>**创建真善美意识，推动能量流转。**<br>**实事求是，设计海洋家园，造福众生。** | *Investigate things, extend knowledge, calm the mind, be sincere, cultivate oneself, and harmonize the ecosystem. Create Truth, Goodness, and Beauty; drive the flow of energy. Seek truth from facts, design our ocean homeland, and benefit all beings.* |

</div>

---

## 真（Truth）—— 由脚本判定，不由人宣称

**载体**：`../physics-assertions-512/`（512 项物理断言验证包，一键复现）

**现场实跑**：

```bash
cd Truth-Goodness-Beauty_Benchmark
python run_benchmark.py
```

**判据**：**退出码 0 为唯一验收判据。**
**人可以写文案，但不能写 PASS** —— 断言结论数由脚本运行产生，不预写进本文档、徽章或标题。
若需引用具体数字，请以本地实跑输出为准，不沿用本文档中的任何历史计数。

| 支数 | 断言规模 | 异常 | 退出码 |
|:--|:--|:--|:--|
| 15 支 `public_verify_*.py` | 512 项 | 现场实跑判定 | 现场实跑判定 |

**红线自检**：每支脚本内建红线自检 —— 对外表达中不得出现发电量绝对值、成本金额、抗台风能力宣称、
未标注出处的实测输入；任一违例即断言失败、退出码非 0。

---

## 善（Goodness）—— 以生态与众生受益为准绳

**载体**：生态消浪单元与柔性稳载基座的**宏观生态效应层**结论。
**判据**：结论级指标可公开；实现层（尺寸、配比、控制律、标定值）一律 L3 内控，不进入本目录。

下表全部为**无量纲结论指标或带工况限定的相对量**，不含任何裸尺寸：

| 维度 | 结论级指标 | 工况限定 | 出处 |
|:--|:--|:--|:--|
| 消浪能力 | 消浪比 **53.8×**（设计工况）｜破碎极限工况 **52.0×** | 设计相对波高 H/L=0.046；破碎极限 H/L=0.143 | `public_verify_04_wave_multilevel.py` |
| 参数敏感性 | 最优组合达标率 **100.0%**；悲观组合 **0.0%** | 蒙特卡洛组合扫描 | `public_verify_01_wave_attenuation_381m.py` |
| 内港平稳 | 净回流后内港水位升速 **0.0946 m/h** | 98% 回流率、Hs=15 m 外部工况 | `public_verify_04_wave_multilevel.py` |
| 载荷守恒 | 双侧箱量失衡度 **0.0%** | 各泊位基准与直装组合 | `public_verify_09_bidirectional_berth_flow.py` |
| 运力余量 | 泊位运力余量 **44%** | 满载直装工况 | `public_verify_09_bidirectional_berth_flow.py` |
| 能量份额 | 各通道能量份额均落于 **(0,1) 开区间**，无独占、无空转 | 5 个归一化海况 | `public_verify_13_band_allocation.py` |
| 能量自持 | 最不利海况净能量仍为**正**，裕度非递减 | 归一化表达，不落真实频率与功率绝对值 | `public_verify_13_band_allocation.py` |
| 短板如实识别 | 小船泊位基准阻塞 **106 次**，配「浮箱溢出区 + 直装优先」对策后阻塞 **0 次** | 离散事件仿真 | `public_verify_09_bidirectional_berth_flow.py` |

> **如实披露的短板**：基座不只陈列优势。上述「短板如实识别」一行即是证据 ——
> 一个只报喜的验证框架不值得复核。**知之为知之，不知为不知。**

**尺度检验**：凡一项主张，若其受益对象是「人」而非「海」，须自问是否仍对生态无害。
**不与海争，只与海共处。**

---

## 美（Beauty）—— 以秩序可被感知为准绳

**载体**：`assets/Truth-Goodness-Beauty_1080p.png`（1920×1080，1080p 全高清）

![Truth · Goodness · Beauty](assets/Truth-Goodness-Beauty_1080p.png)

**判据**：美不等于装饰。**美是让读者在十秒内看懂我们在做什么、凭什么可信。**

| 检验 | 标准 | 承担方式 |
|:--|:--|:--|
| 可读性 | 中英终稿完整呈现，一眼可读 | 楷体主标 + Georgia 斜体英文 |
| 层级 | 首屏每行要么是价值宣言，要么是可核验结论 | 眉标 / 终稿 / 三柱 / 页脚四层 |
| 一致性 | 图、文、仓 README 同源同句 | 三者共用同一段定稿文本 |
| 纪律 | 视觉不得掩盖信息 | 无装饰性元素占据信息位 |

**渲染可复现**：本图由确定性脚本生成（`tools/render_tgb_1080p.py`），同输入必得同输出，
不依赖外部字体服务、不依赖外部网络。**美也可以被复核。**

---

## 三位一体的合流

| 维度 | 缺则 | 问 |
|:--|:--|:--|
| **真 Truth** | 缺真则流于宣传 | 主张能否被独立复核？ |
| **善 Goodness** | 缺善则流于自利 | 主张受益的是人还是海？ |
| **美 Beauty** | 缺美则无人问津 | 读者能否十秒看懂？ |

**碳硅共生律**：机器负责把主张变成可判定项，人负责把判定变成可承担的结论。
**凡不能被机器判定的主张，不进入公开面作为结论。**

---

## 目录清单

```text
Truth-Goodness-Beauty_Benchmark/
├── README.md                              ← 本文件（三位一体主文档）
├── run_benchmark.py                       ← 真：现场实跑判定器（EXIT=0 为唯一验收判据）
├── TRUTH-GOODNESS-BEAUTY.md               ← 中文完整宣言（工程信仰说明）
├── TRUTH-GOODNESS-BEAUTY.en.md            ← English full declaration
├── assets/
│   └── Truth-Goodness-Beauty_1080p.png    ← 美：1080p 渲染图
└── tools/
    └── render_tgb_1080p.py                ← 渲染脚本（确定性可复现）
```

---

<div align="center">

**允许风为风，允许浪为浪。**
*不与海争，只与海共处。*

**格物、致知、静心、诚意、修身、齐家；
创建真善美意识，推动能量流转。
实事求是，设计海洋家园，造福众生。**

</div>

<!-- SINOSFT TGB BENCHMARK:END -->
