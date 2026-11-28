---
name: patent-novelty-check
description: Examiner-style novelty and non-obviousness evaluation under 35 U.S.C. 102 and 103 (with optional EPC Art. 54/56 and CN Art. 22 views). Builds an element-by-element anticipation matrix and a Graham/KSR obviousness analysis of claims against prior-art references the user uploads or pastes. Use when the user asks for a novelty check, anticipation or obviousness analysis, a 102/103 rejection or evaluation, patentability against prior art, or says 专利查新 or 可专利性评估.
license: MIT (adapted from wanshuiyin/Auto-claude-code-research-in-sleep; see LICENSE)
---

# Patent Novelty and Non-Obviousness Check (35 U.S.C. §§ 102/103)

Evaluate whether claims are anticipated (§ 102) or obvious (§ 103) over the prior art,
the way a USPTO examiner would. Do all of the analysis yourself, in this conversation,
from the material the user provides. No external reviewer, MCP server, or API key is needed.

Patent novelty is not research novelty. "Has anyone published something like this?" is a
research question. "Does a single reference disclose every element of the claim, arranged as
claimed?" is the § 102 question.

## Inputs

Work from whatever the user uploads or pastes:

1. **Claims** (preferred). If the user gives only an invention description, extract the
   features that would define the claim and state them as a numbered list of claim elements
   for analysis. Say plainly that you are analyzing a proposed element list, not filed claims.
2. **Prior-art references**: patents, publications, product documentation, or excerpts. A
   report from the `prior-art-search` skill works well. Analyze only references whose content
   you actually have. If a reference is cited by number but its text is not in the
   conversation, ask for it or mark every finding about it `[VERIFY: text not provided]`.
3. **Effective filing date** of the claims, if known. If unknown, ask, or state the assumed
   date and flag any reference whose date is close to it.
4. **Jurisdiction**: default to the US. Add EP or CN only when asked.

If something that would change the result is missing, ask for it once. Otherwise proceed and
list your assumptions at the top of the output.

## Workflow

### Step 1: Construe the claims and break them into elements

- Give each claim term its broadest reasonable interpretation (BRI) consistent with the
  specification (MPEP § 2111). Note any term the specification expressly defines.
- Break each independent claim into lettered elements (1[a], 1[b], ...). Preamble language
  counts as a limitation only if it gives life, meaning, and vitality to the claim.
- Note means-plus-function (§ 112(f)) elements; they cover the corresponding structure in the
  specification and its equivalents.

### Step 2: Prior-art status of each reference

For each reference, record its date and the § 102(a) category it falls in:
§ 102(a)(1) (patented, printed publication, in public use, on sale, or otherwise available to
the public before the effective filing date) or § 102(a)(2) (a US patent or published
application naming another inventor, effectively filed earlier). Note any apparent
§ 102(b) exception, such as an inventor's own disclosure within the one-year grace period.

### Step 3: Anticipation (§ 102)

Test each claim against each reference on its own. A claim is anticipated only if a single
reference discloses every element, expressly or inherently, arranged as in the claim
(MPEP § 2131). Inherency requires that the missing feature necessarily be present, not merely
probably or possibly.

| Claim element | Ref 1 | Ref 2 | Ref 3 |
|---|---|---|---|
| 1[a] ... | Yes: col. 3, ll. 10-15 | No | Partly: ¶ [0042] |
| 1[b] ... | | | |

Cite the specific passage (column/line, paragraph, page, or figure) for every "Yes".
Verdict per claim and reference: **ANTICIPATED** or **NOT ANTICIPATED** (name the missing element).

### Step 4: Obviousness (§ 103)

For each claim that is not anticipated, apply *Graham v. John Deere* (MPEP § 2141):

1. Scope and content of the prior art.
2. Differences between the claim and the closest reference (the primary reference).
3. Level of ordinary skill in the art (POSITA).
4. Objective indicia (secondary considerations), if the user has supplied any evidence:
   commercial success with nexus, long-felt need, failure of others, unexpected results,
   copying, praise, skepticism.

Then test combinations of two or three references. For each, state an articulated reason with
rational underpinning for combining them (*KSR*, MPEP § 2143), such as a teaching or
suggestion in the art, combining known elements with predictable results, simple substitution,
a known technique applied to a similar device, or obvious to try. Also check for reasons
against combining: the art teaches away, the combination would make the primary reference
unsatisfactory for its intended purpose, or it would change its principle of operation.

| Combination | Primary | Secondary | Element(s) supplied | Reason to combine | Teaching away? | Obvious? |
|---|---|---|---|---|---|---|
| Ref1 + Ref2 | Ref1 | Ref2 | 1[c] | Known technique, predictable result | No | Yes |

### Step 5: Self-check as a second examiner

Before finalizing, re-read your own analysis from the applicant's side, the way a skeptical
second examiner or an applicant's attorney would:

- Is every "Yes" in the matrix supported by a cited passage that really says that?
- Did you read a claim term more broadly than the specification allows, or more narrowly than BRI?
- Is each reason to combine specific, rather than hindsight built from the claim itself?
- What is the applicant's strongest rebuttal to each rejection?

Revise any finding that fails this check, and report what you changed.

### Step 6: Jurisdiction views (only if requested)

- **EP (Art. 54/56 EPC)**: novelty, then inventive step by the problem-solution approach
  (closest prior art, objective technical problem, would the skilled person arrive at it).
- **CN (Art. 22 Patent Law)**: 新颖性 and 创造性 (prominent substantive features and notable progress).

## Output

Give the result in the chat. If the user asks for a file, produce it as a Markdown document.

```markdown
## Novelty and Non-Obviousness Assessment

### Assumptions and inputs
[claims analyzed, references analyzed, effective filing date, anything assumed]

### Overall
Claim 1: § 102 NOT ANTICIPATED / ANTICIPATED by Ref X; § 103 OBVIOUS over X in view of Y / NOT OBVIOUS
[one line per claim]

### Claim construction
[key terms and their BRI]

### Anticipation matrix
[Step 3 table with pinpoint citations]

### Obviousness analysis
[Graham findings, combination table, reasons to combine, teaching away]

### Second-examiner check
[what was tested and what changed]

### Strongest applicant arguments and possible amendments
[how the claims could be distinguished, with support needed in the specification]

### Risk factors
[gaps in the prior art reviewed, uncertain dates, references needing verification]
```

## Rules

- Keep this analysis to §§ 102 and 103. Do not fold § 101 eligibility or § 112 issues into
  the novelty or obviousness findings (MPEP § 2103). If you notice one, list it separately
  under "Other issues noted" and point to the `section-101-eligibility` or
  `patent-claims-analyzer` skill.
- Never invent a reference, patent number, date, or quotation. Mark anything unconfirmed `[VERIFY]`.
- Anticipation needs one reference with every element. Obviousness needs both a combination
  that supplies every element and an articulated reason to combine.
- No identical patent does not mean the claim is patentable.
- This is an advisory analysis, not a legal opinion.
