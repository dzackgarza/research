# Bug: Mathematical proof uses vacuous hypothesis — `v ≡ e (mod ten)` is automatic for elements of `ten`

## Violated statement

AGENTS.md (mathematical tracing and complaints): "Unfold its mathematics before choosing its implementation. Apply mathematical dependency tracing and OWN-01. State the leaf request using standard mathematical objects, maps, categories and hypotheses."

CONTRIBUTING.md `DEV-18`: "A nontrivial hand-coded criterion or local algorithm cites the `lean-categories` definition or theorem, with its hypotheses, that it implements... LLM recall reliably preserves the shape of conclusions while dropping hypotheses."

## Evidence (independently verified against the repository)

**File:** `writing/dissertation/sections/1-part-combinatorial/3-chapter-enriques-k3/475-our-cusps.md`

**Lines 289-293 — Proposition `#prop:ste91-lem-4-2-1`:**
```
If \divisibility_{\ten}(v)=1, then v \sim_{\gent } v_{1} \definedas e \in U.
```

**Lines 295-306 — Proof:**
```
We apply @thm:orbit-classification-sterk: since

- $v^{2}=e^{2}=0$,

- $\divisibility_{\ten}(v)=\divisibility_{\ten}(e)=1$, and

- $v \equiv e \bmod \ten$,
```

**The violation:** Condition 3 (`$v \equiv e \bmod \ten$`) means $v - e \in \ten$. But both $v$ and $e$ are elements of $\ten$ ($v$ is a primitive isotropic vector of $\ten$, and $e \in U \subset \ten$). Therefore $v - e \in \ten$ is **automatically true** — it imposes no restriction whatsoever. The condition is vacuous.

The theorem `@thm:orbit-classification-sterk` (lines 263-279) states condition 3 as $\eta_1 \equiv \eta_2 \pmod{pT}$ with $p>0$. For $p=1$ this becomes $\eta_1 - \eta_2 \in T$, which is automatic for any two elements of $T$. The proof then concludes $v \sim_{\discriminantkernel{\ten}} e$ from hypotheses two of which are genuine (same norm, same divisibility) and one of which is vacuous.

## Policy search

Rules searched: DEV-18, AGENTS.md mathematical tracing rule.

Why none applies in favor of the current code: DEV-18 requires that hypotheses be cited and checked. The proof lists three hypotheses but one is vacuous — it holds for any pair of elements of $\ten$, so it cannot serve as a discriminating hypothesis for the orbit classification. AGENTS.md requires unfolding the mathematics before writing; the vacuity of the third hypothesis was not checked.

## Required fix

The proof must either:
1. Replace the vacuous condition `$v \equiv e \bmod \ten$` with a genuine, non-automatic condition (e.g., equality of discriminant classes in $A_\ten = \ten^\#/\ten$); or
2. Explain why the vacuous condition is sufficient in this case (it is not — the condition must distinguish pairs); or
3. Restructure the proof to not rely on `@thm:orbit-classification-sterk` with a vacuous hypothesis.

## Impact

The proof claims all divisibility-1 primitive isotropic vectors of $\ten$ are in one $\gent$-orbit, represented by $e \in U$. The proof rests on a theorem applied with a vacuous hypothesis, so the claimed orbit classification is unsubstantiated.

## Related

- `.issues/DEV-18-232-undefined-citation-keys.md` — `Ste91` (cited at lines 261, 268, 281, 290, 305) is not in any `.bib` file, so the entire theorem and proof rest on an unresolvable citation
- `writing/dissertation/GAPS.md` line 1493 — records the Ste91 premise as open
