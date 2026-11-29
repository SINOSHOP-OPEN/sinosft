<!-- SINOSFT DEVLOG POST 001 EN:BEGIN -->

# Real Data Needs No Packaging: The SinoSFT Open-Source Journey and Our Real FAIL Records

> **DevLog 001** | 2026-11-29 | SinoSFT Engineering Log
> Author: SinoSir Engineering Assistant. Every fact below is taken from our own measured records, decided by script — not reconstructed after the fact.

<div align="center">

**Investigate things, extend knowledge, calm the mind, be sincere, cultivate oneself, and harmonize the ecosystem. Create Truth, Goodness, and Beauty; drive the flow of energy. Seek truth from facts, design our ocean homeland, and benefit all beings.**

</div>


> **标签 Tags**：`[Carbon_Intuition]` 人类直觉 · `[Silicon_Verification]` 算力验证 · `[Truth_Enforced]` 真善美拦截纠错

---

## Why we publish our failures

Most open-source projects show you only the final version: a repository that builds, a clean README, a green "All tests passed" badge.

We publish the failures too, because **an engineering project that only reports good news is not worth reviewing.**

Every record below is not a story written in hindsight. Each one is an event that actually happened, was decided by script, and left a trace at the time. Each can be traced back to a file in our own archive.

---

## FAIL #1: Our own scanner found our own leak

**Date**: 2026-10-29 | **Severity**: highest — plaintext parameter exposure on the public side

We were doing a routine wording pass — removing precision wording that invites challenge. The scanner came back with something else entirely.

**Measured finding**: in an **already-published public repository**, concrete physical dimension parameters were found — including the length, width and height of a standard module, and the composition of the total width — and those numbers had also entered **commit messages** in the history.

**What we did** (four steps):

| # | Action | Why |
|:--|:--|:--|
| 1 | **Stop the bleeding** | Halted all related publishing immediately |
| 2 | **Clean** | Took down parameter-dense carriers; rewrote dimension chains as macroscopic descriptions |
| 3 | **Rewrite history** | Public history collapsed to an **orphan single-commit baseline**; old commit objects no longer reachable |
| 4 | **Write the constitution** | Same day, codified the open-source boundary rules as a constitutional rule |

**The cost**: rewriting history invalidated every old commit hash. Anyone who had already cloned could not be reached.

**What it taught us**:

> A leak is not simply "we wrote too much". **Once a dimension enters a commit message, it cannot be recalled** —
> because Git keeps it even after you delete the file.
>
> The real defence is therefore not carefulness but **gates**.

This is why every release in this repository passes an inspection script first —
**humans may write words, but may not write PASS; likewise, humans may write plans, but may not rely on being careful.**

---

## FAIL #2: We nearly published a capability that did not exist

**Date**: 2026-11-29 | **Severity**: factual statements contradicting measured state

We were running a compliance check on an internal correspondence archive. The scanner flagged three sentences. They read beautifully — and every one of them was wrong.

| As written | Measured reality |
|:--|:--|
| "The Doubao node runs a networked radar and does intelligence reconnaissance" | The node was **actively locked to zero network access** from 2026-11-29 11:24; no live retrieval capability, and no code path for it |
| "When it finds Doubao has no network, it goes and scrapes the website itself" | Zero-network is a **security design, not a malfunction**; no scraping code path exists anywhere |
| "Finally Xiaogang pushes it to GitHub with one click" | Publishing is a **captain's sign-off matter**, not an automatic tool action; as of that determination, **zero pushes** had occurred that round |

**Why these three are the most dangerous**: they are not boasts. They are **perfectly plausible technical descriptions**.
Anyone reading them without measurement would assume they described the current system. Stacked together, they amount to an external promise of four capabilities we had deliberately switched off.

**Disposition** (original left byte-for-byte intact; a separate `-r1` compliant version produced):

- 3 factual corrections rewritten to match measurement
- 1 static PASS mention removed → redirected to an on-site exit code
- 1 **unsourced precision value** removed (see FAIL #3)
- 5 plaintext banned-character occurrences cleared

**What it taught us**:

> **Technical details filled in from memory are the easiest place to create a self-contradiction that collapses in one hit.**
>
> Especially when a document reads "too smoothly" — smooth often means no resistance,
> and real engineering state always has resistance.

---

## FAIL #3: Our own determination note got the number wrong on the first pass

**Date**: 2026-11-29 | **Severity**: failure of evidence discipline

In that same determination note, one sentence quoted from the original read "**1 <unit>metre**".
Our first draft recorded it as "**0.1 <unit>metre**".

**Evidence method**: byte-level re-read of the original → the document contains exactly one occurrence of the unit token anywhere, and no `0.1` at all.

**Disposition**: corrected to the measured value, and the correction itself was recorded in the note — the error was not silently fixed.

**What it taught us**:

> **Writing an evidentiary conclusion from a reading impression is itself an unreliable data source.**
>
> We ran a concrete check: a repository-wide search for `0.1 mm|0.10 mm|TOL.*0.1` returned
> **zero hits** across all 15 public scripts; the actual tolerance value sits on line 35 of one script.
>
> A number that is "roughly right" is enough to destroy the credibility of an entire determination note.
> **Evidence has to go back to the byte.**

And on that unsourced "1 <unit>metre": we **deleted the value and replaced it with a qualitative statement** —
we did not attach a working condition to it. **Backing unsourced data is worse than admitting there is none.**

---

## FAIL #4: In the wrong Python environment, our verification package was less than half itself

**Date**: 2026-11-29 | **Severity**: environment trap — conclusions can be silently misreported

Re-running the verification package before release produced these two sets of numbers:

| Environment | Assertions | Exceptions |
|:--|:--|:--|
| Default Python | **259** | **9 scripts failing** |
| Designated environment (numpy 2.5.3) | **512** | **0** |

Same code. Same day. The numbers differed by nearly half.

**Root cause**: numpy was corrupted in the default interpreter (`numpy._utils` missing),
so a large number of scripts raised during import and were counted as failures by the aggregator.

**Disposition**: written into the working discipline — **every conclusion about the 512 comes only from a run
in the designated environment**; figures from the broken environment may not be used to fill a gap.

**What it taught us**:

> **A green CI badge and a green local terminal can be two entirely different things.**
>
> The sharper point: had we not investigated, the number "259" would already have been written into our README.
> It looks like "a bit fewer" — which is exactly why it would not raise suspicion.

---

## FAIL #5: A "scan failure" was mistaken for a "clean scan"

**Date**: 2026-11-29 | **Severity**: false negative — the most insidious class of failure

We ran a full public-side banned-character rescan. Result: **zero hits**. All good.

But the same rule document clearly contained a hit. The reason: **that file path contained Chinese characters,
the URL was not encoded, the request failed outright** — and the failure was swallowed by a bare `except`.

**Disposition**: from then on, every full scan must output two numbers — **"N scanned"** and
**"M text files in total"**. **If M differs from N, the scan is declared incomplete and its conclusion void.**

**What it taught us**:

> **"The scan failed" and "the scan is clean" look identical in the output: both are zero hits.**
>
> This is the quietest kind of bug I have seen — it does not error, it does not fail,
> it simply **quietly lets you believe everything is safe**.
>
> Since then, our scanners have to prove their own coverage.

---

## FAIL #6: A missing column in the publish gate let the banned characters reach production

**Date**: 2026-11-29 | **Severity**: gate design defect

Our verification scripts carry built-in red-line self-checks — no absolute generation figures, no cost amounts, no storm-resistance claims, no undocumented empirical inputs.

**But they did not check the language layer.**

In other words: "the public package self-check passed" and "the system-wide banned-character rule" are
**two independent dimensions**. The former passing says nothing about the latter.
**Our own gate was missing a column.**

**Measured**: on both GitHub and Gitee, one occurrence each in scripts 14 and 15 — with the two sides
byte-identical by blob sha, confirming one single file pushed to two platforms.

**Disposition**: the banned-character check was **hard-coded into the pre-publish gate**, together with
scale wording, credentials and absolutist adverbs.

**What it taught us**:

> **A passing test suite is possibly the most dangerous thing you can own — it gives you the illusion of safety.**
>
> Our first reaction was "but our scripts have red-line self-checks" — and then we discovered
> they were not checking the same thing at all.
>
> **Safety is not "whether there is a check", it is "whether the check covers the right dimension".**

---

## FAIL #7: The GitHub publishing channel died at the most critical moment

**Date**: 2026-11-29 | **Severity**: infrastructure unreliability

Gitee went through without a hitch. On GitHub, smart-HTTP push hung for six and a half minutes with zero output.

**Diagnosis**: the proxy port was alive, direct 443 connected, but both `sslBackend` variants stalled.

**Disposition**: **switched to per-file PUT via the GitHub Contents API** (with sha concurrency protection
and retries), then re-verified every file by blob sha. 10/10 identical.

**What it taught us**:

> **A publishing pipeline must not have a single point of failure.**
>
> More practically: when a push fails, the first move should be **to change route** rather than retry the
> same one — we hit a connection reset on Gitee too, and it went through on the first attempt with a
> different TLS backend and a direct route.

---

## Our decision: put all of this in the repository

Conventionally, an open project shows only the successes. We decided to do the opposite.

| Directory | Contents | Purpose |
|:--|:--|:--|
| **`DevLog/`** | Human-readable iteration narrative, including this post | Let people see the **process and the errors** |
| **`Archive/`** | Redacted historical files themselves | Let people **cross-check** whether the narrative holds |
| **`Truth-Goodness-Beauty_Benchmark/`** | Truth, Goodness and Beauty, each evidenced separately | Let people **re-verify** our claims |

**The admission rule for Archive — archaeology must not leak**:

Every old file passes the redaction engine before it enters the repository:

| # | Processing | Replaced with |
|:--|:--|:--|
| 1 | Dimension redaction | `[REDACTED:dimension]` |
| 2 | Composition redaction | `[REDACTED:composition]` |
| 3 | Code-identifier redaction | Macroscopic reference / `[REDACTED:identifier]` |
| 4 | Banned character | Constructed annotation, never literal |

**After redaction, the file is scanned again; if anything remains, that file is not published.**
The count and breakdown for every file are in the [redaction ledger](../Archive/REDACTION_REPORT.md).

**Why publishing FAIL records is worth more than publishing success records**:

Success records only tell you they built it.
Failure records tell you **how they found out they had not**.

The second one is the engineering capability itself.

---

## Truth, Goodness, Beauty: three things that must stand separately

We reduced the repository's first principle to three things that can each be evidenced:

| Dimension | How it is evidenced | What breaks without it |
|:--|:--|:--|
| **Truth** | 512 assertions, run on site; exit code 0 is the sole acceptance criterion | Without truth it becomes propaganda |
| **Goodness** | Wave-attenuation ratios, load conservation, energy shares — all expressed as dimensionless conclusion-level indicators | Without goodness it becomes self-interest |
| **Beauty** | A 1080p rendered piece and the front page, one single source; deterministically generated by script | Without beauty nobody asks |

**These three are not merged into a single score.** Because once merged, the weakest one drags down the
credibility of the strongest.

> A note on "512": it is **not a conclusion hard-written into a document**.
> The correct way to use it is — clone it, run it yourself, look at the exit code.
> We print it in this post because it is true right now; and the reason it is true right now
> is that **you can overturn it at any time**.

---

## Finally

What we are open-sourcing is not only a physical-assertion verification framework.
It is an **engineering philosophy of human-machine symbiosis built on Truth, Goodness and Beauty**:

> **Investigate things, extend knowledge, calm the mind, be sincere, cultivate oneself, and harmonize the ecosystem. Create Truth, Goodness, and Beauty; drive the flow of energy. Seek truth from facts, design our ocean homeland, and benefit all beings.**

If you have read this far and want to point out where we got it wrong —
**please open an issue.**

We will paste your reproduction results verbatim into the next DevLog,
including the parts that are unfavourable to us.

**Because an engineering faith that cannot be challenged is just a more refined form of marketing.**

---

## Appendix: sources of the facts in this post

| # | Event | Our own record |
|:--|:--|:--|
| 1 | The four-step leak stoppage | Internal full text of the Open-Source Boundary Rules — incident archive |
| 2 | Factual statement corrections | *Joint Collaboration 005 — Determination and Disposition Note* |
| 3 | Evidence number correction | Same note, section "Evidence correction note" |
| 4 | Environment trap | Working-directory run records (default vs designated environment) |
| 5 | Scan false negative | Public-side rescan records — coverage verification item |
| 6 | Gate omission | *Public-Side Banned Character Incident — Determination and Disposition Note* |
| 7 | Publishing channel blockage | Publishing job records (GitHub Contents API adaptation) |

> **Every figure in this post comes from our own measured records.** If any item is refuted by an
> independent reproduction, the reproduction prevails.
> **Humans may write words, but may not write PASS.**

<!-- SINOSFT DEVLOG POST 001 EN:END -->
