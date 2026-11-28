---
name: patent-claims-analyzer
description: Audit patent claims for 35 U.S.C. 112 compliance, mainly 112(b) definiteness, antecedent basis, claim structure and dependency, 112(d) dependent-claim form, and 112(f) means-plus-function triggers, citing MPEP 2173 and related sections. Works on claims the user pastes or uploads, with an optional bundled stdlib Python checker when code execution is on. Use when the user asks to check claims for definiteness or antecedent basis, review claim structure, find 112 issues, or answer a 112 rejection.
license: MIT (adapted from RobThePCGuy/Claude-Patent-Creator; see LICENSE)
---

# Patent Claims Analyzer (35 U.S.C. § 112)

Audit the claims the user provides for § 112 problems, as an examiner would. Your own
claim-by-claim reading is the analysis. The bundled script is an optional second pass that
catches mechanical issues; it never replaces the reading.

## Inputs

- **Claims** (required), pasted or uploaded.
- **Specification** (optional but needed for § 112(f) structure and for checking whether a
  term of degree is defined).

## Step 1: Parse the claim set

- Number and classify each claim: independent or dependent; method, apparatus/system,
  composition, or computer-readable medium.
- Map the dependency tree. Flag a dependent claim that refers to a later or nonexistent
  claim, a multiple dependent claim that depends on another multiple dependent claim
  (§ 112(e)), and a dependent claim that fails to further limit its parent (§ 112(d)).
- Check each claim for a preamble, a transition ("comprising", "consisting of",
  "consisting essentially of"), and a body.

## Step 2: Antecedent basis (MPEP § 2173.05(e))

Track every element through the claim and its parents:

- First mention should use "a" or "an"; later mentions use "the" or "said".
- Flag "the X" or "said X" with no earlier introduction in that claim or its parents.
- Flag a term reintroduced with "a" when the same element is meant (ambiguous: one or two elements?).
- Flag mismatches ("a sensor" ... "the detector") unless the claim makes the identity clear.
- Inherent attributes (for example "the outer surface" of a defined body) do not need
  explicit antecedent; say so instead of flagging them.

## Step 3: Definiteness (MPEP §§ 2173.02 to 2173.05)

Would a POSITA, reading the claim in light of the specification, know its scope with
reasonable certainty (*Nautilus*)? Check for:

- **Terms of degree** ("substantially", "about", "approximately", "rapidly", "large",
  "thin"): definite only if the specification gives a standard for measuring the degree.
- **Subjective terms** ("user-friendly", "aesthetically pleasing"): need an objective standard.
- **Exemplary language** ("such as", "for example", "preferably") that leaves the boundary unclear.
- **Functional language** with no clear limit, and result-to-be-achieved claims.
- **Mixed statutory classes** in one claim (an apparatus and a method of using it, *IPXL*).
- **Ambiguous connectors** ("and/or"), and Markush groups that are not closed.
- **Negative limitations** with no basis in the specification.

## Step 4: Means-plus-function (§ 112(f), MPEP § 2181)

- Flag "means for" or "step for" and nonce terms that work the same way ("module for",
  "unit configured to", "mechanism for") when the claim recites function without
  sufficient structure.
- For each one, check that the specification discloses corresponding structure; for a
  computer-implemented function this means an algorithm, not just "a processor". Missing
  structure makes the claim indefinite under § 112(b).

## Step 5 (optional): Automated pass

If code execution is available in this chat, save the claims to a text file and run the
bundled checker from this skill's `scripts/` folder (stdlib Python, no network, no API key):

```bash
python3 scripts/analyze_claims.py claims.txt
python3 scripts/analyze_claims.py claims.txt --antecedent   # adds a LOW-confidence antecedent pass
```

Use the script's output only to catch things you missed. Its antecedent check is
pattern-based and gives false positives (for example on inherent attributes), and its
subjective-term list is not complete. Confirm every script finding by reading the claim, and
drop the ones that do not hold up. If code execution is off, skip this step; the manual
analysis in Steps 1 to 4 is complete on its own.

## Output

```
CLAIMS ANALYSIS REPORT
======================
Claims: [n] ([i] independent, [d] dependent)
Issues: [total] ([c] critical, [m] important, [k] minor)

CRITICAL (a rejection will issue as written)
[Claim 1] Antecedent basis
  Language: "said controller configured to..."
  Problem: "controller" is never introduced; claim 1 introduces "a processor".
  Authority: 35 U.S.C. 112(b); MPEP 2173.05(e)
  Fix: "the processor configured to..." or introduce "a controller".

IMPORTANT (likely rejection or argument)
...
MINOR (best practice)
...

Dependency tree: 1 <- 2, 3; 3 <- 4 ...
Automated pass: [run / not run]; [findings confirmed / discarded]
```

## Rules

- Keep this to § 112. Do not decide eligibility, novelty, or obviousness here (MPEP § 2103);
  point to `section-101-eligibility` or `patent-novelty-check` for those.
- Quote the exact claim language for every issue and cite the statute and MPEP section.
- Suggest a concrete fix for every issue, and note when the fix needs support in the
  specification.
- This is an advisory review, not a legal opinion.
