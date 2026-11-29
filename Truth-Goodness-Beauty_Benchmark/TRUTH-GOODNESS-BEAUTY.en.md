# SinoSFT Truth-Goodness-Beauty Benchmark — Engineering Credo (English)

> Companion files: `README.md` (main document) · Chinese full declaration: `TRUTH-GOODNESS-BEAUTY.md`
> Position: the complete statement behind the three-part benchmark in this directory.

---

## I. Why this benchmark exists

Open-source projects do not lack code. What they lack is a **reason to be believed**.
We split that reason into three things that can each be evidenced on their own:

- **Truth** — can the claim be independently re-checked?
- **Goodness** — does the claim benefit people, or the sea?
- **Beauty** — can a reader understand it in ten seconds?

They stand separately and do not substitute for one another.
**Without Truth it is propaganda; without Goodness it is self-interest; without Beauty nobody asks.**

---

## II. Truth — decided by script, never claimed by hand

The 512-assertion physical verification package is where our **falsification capability** lives.
It does not prove that "this structure will certainly be buildable".
What it proves is that, under a given public input, this set of physical relationships is
**self-consistent within the scripts**. That is the only thing we are willing to put forward.

**Discipline**: humans may write words, but may not write PASS.
Assertion counts are produced by an actual on-site run; exit code 0 is the sole acceptance criterion.
They are never pre-written into documentation, badges or titles, and historical numbers are never reused.

> How to re-check: `python Truth-Goodness-Beauty_Benchmark/run_benchmark.py`

---

## III. Goodness — measured against ecology and the benefit of all beings

If an engineering work benefits only the people who use it while harming the sea,
it is not something we would have built.

So in our language "Goodness" is not charity. It is an **engineering constraint**:

- Wave-attenuation results are expressed as **dimensionless ratios** (53.8x at design condition,
  52.0x at the breaking limit), not as "how many metres of wave were blocked" —
  the former is capability, the latter is cost.
- Inner-harbour calm is expressed as a **rise rate with explicit working conditions**
  (0.0946 m/h at 98% backflow rate, external Hs = 15 m).
- Energy shares are required to fall in the **open interval (0,1)**: no monopoly, no idling,
  degraded shares return to the pool — **no energy black hole**.
- Load conservation is expressed as **0.0% imbalance**, not as "how many containers were carried".

**Scale test**: for any claim whose beneficiary is "people" rather than "the sea",
ask whether it is still harmless to the ecology.

**Do not contend with the sea; dwell with it.**

---

## IV. Beauty — measured as order that can be perceived

Beauty is not decoration. **Beauty is letting a reader understand in ten seconds what we are doing
and on what grounds they should believe it.**

We therefore treat this as an engineering metric:

- Four-layer first-screen structure: kicker → value statement → three pillars → footer,
  **each layer with exactly one job**.
- Image, text and repository README are **sourced from one single passage** — the same verbatim
  text, not a word apart.
- The rendered image is produced by a **deterministic script**: identical input yields identical
  output, with no dependency on external font services or networks.
  **Beauty, too, can be re-checked.**

---

## V. Carbon-silicon symbiosis

> **Absorbing silicon-based energy in human-machine co-creation, oriented by Truth, Goodness and
> Beauty, creating dual value in both material and spiritual terms.**

Carbon-based (human) supplies value judgement, boundary rulings, aesthetic orientation and ethical
choice. Silicon-based (machine) supplies compute, exhaustive search, reproducible decision-making
and tireless verification.

**The law of carbon-silicon symbiosis**: the machine is responsible for turning claims into
decidable items; the human is responsible for turning decisions into assumptions that can be
carried. **Any claim that cannot be judged by machine does not enter the public layer as a conclusion;
any commitment that cannot be carried by a human does not enter engineering as a promise.**

### Dual value (material and spiritual — equally important)

| Layer | Content |
|:--|:--|
| **Material value** | Reproducible verification conclusions, deliverable open-source code and data, records that third parties can independently re-check |
| **Spiritual value** | An engineering belief oriented by Truth, Goodness and Beauty, a quotable statement of values, a spiritual anchor for fellow travellers |

They stand separately and do not substitute for one another:
material value must not be dressed up as an unverifiable promise by spiritual value;
spiritual value must not use material value as a pretext to insert undetermined conclusions.

---

## VI. The chain of benefit

> **Let the wind be wind, and the wave be wave.**

Ocean generates power → power sustains bridges → bridges build cities → cities bless the people → all dwell in security.

Every verification at the engineering layer lays a re-checkable foundation for "can this be built".
The endpoint at the social layer is not to deliver a structure, but to let those who use it benefit.
The endpoint at the ecological layer is a benefit that does not come at the cost of harming the sea —
a hard constraint, not a rhetorical flourish.

---

<div align="center">

**Investigate things, extend knowledge, calm the mind, be sincere, cultivate oneself, and harmonize the ecosystem. Create Truth, Goodness, and Beauty; drive the flow of energy. Seek truth from facts, design our ocean homeland, and benefit all beings.**

</div>

*SinoSir Engineering Assistant — conclusions are decided by scripts actually run, never hand-written as PASS.*
