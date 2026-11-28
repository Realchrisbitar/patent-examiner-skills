---
name: section-101-eligibility
description: Examiner-style 35 U.S.C. 101 subject matter eligibility analysis following the USPTO MPEP 2106 two-step Alice/Mayo framework - Step 1 statutory category and utility, Step 2A Prong One judicial exception, Step 2A Prong Two practical application, Step 2B significantly more - kept separate from 102, 103 and 112 per MPEP 2103. Use when the user asks whether a claim is patent eligible, about an Alice or Mayo rejection, abstract ideas, laws of nature, natural phenomena, software or diagnostic method eligibility, or a 101 rejection or response.
license: MIT
---

# § 101 Subject Matter Eligibility (MPEP § 2106)

Decide, claim by claim, whether each claim is directed to patent-eligible subject matter,
the way a USPTO examiner applies MPEP § 2106. Work only from the claims, specification, and
any evidence the user uploads or pastes. Everything happens in this conversation.

## Ground rules

1. **Claim by claim.** Analyze each independent claim, then each dependent claim for any
   additional element that changes the result. Never decide eligibility for "the invention"
   in the abstract.
2. **Claim as a whole, BRI first.** Give the claim its broadest reasonable interpretation
   (MPEP § 2111) before starting. Analyze the claim as a whole, not a summary or gist of it.
3. **Anti-consolidation (MPEP § 2103).** Section 101 is its own ground. Do not use novelty,
   non-obviousness, or § 112 findings to decide eligibility, and do not let § 101 findings
   leak into those grounds:
   - A claim is not ineligible because it is old or obvious, and not eligible because it is
     new. Novelty is irrelevant at Step 2A.
   - At Step 2B, "well-understood, routine, conventional" (WURC) is a factual question that
     needs evidence (MPEP § 2106.05(d)). It is not shown just by finding the element in one
     prior-art reference, and it is not the § 102/103 analysis.
   - If you notice a § 102, § 103, or § 112 issue, put it under "Other issues noted (not part
     of the § 101 analysis)" and point to the matching skill.
4. **Streamlined analysis (MPEP § 2106.06).** If the claim's eligibility is self-evident
   (for example a claim to a specific machine whose recited exception, if any, is clearly
   not monopolized), you may say so and stop, giving the reason.

## Step 0: Construe the claim

- Quote the claim. Label each limitation ([a], [b], ...).
- State the BRI of terms that affect the analysis (for example whether "processor"
  means a general-purpose computer).
- Note what the specification says the improvement is; you will need it at Prong Two.

## Step 1: Statutory category and utility (MPEP §§ 2106.03, 2107)

- Is the claim, as a whole, to a **process, machine, manufacture, or composition of matter**?
  Name the category.
- Not eligible at Step 1: transitory signals per se, a human organism, software or data
  per se with no tangible medium, a mere arrangement of information.
- Note claims that could read on a transitory medium (a "computer-readable medium" with no
  "non-transitory" limitation) as a Step 1 issue.
- **Utility (§ 101, MPEP § 2107)**: does the specification assert a specific, substantial,
  and credible utility, or would one be readily apparent? Flag inventions whose stated use is
  vague ("useful as a research tool" alone), speculative, or incredible (for example a
  perpetual motion machine).

If Step 1 fails, the claim is ineligible; say so, and still finish Step 2 if the user wants
a complete record.

## Step 2A Prong One: Does the claim recite a judicial exception? (MPEP § 2106.04)

Identify the specific limitations that recite an exception. "Recites" means the exception
is set forth or described in the claim, not merely involved in it.

**Abstract idea groupings (MPEP § 2106.04(a)(2))**:

- **Mathematical concepts**: mathematical relationships, formulas or equations, and
  mathematical calculations, whether written as symbols or in words.
- **Certain methods of organizing human activity**: fundamental economic practices
  (hedging, insurance, mitigating risk); commercial or legal interactions (contracts,
  advertising, marketing, sales, business relations); managing personal behavior,
  relationships, or interactions between people (social activities, teaching, following
  rules or instructions).
- **Mental processes**: concepts performed in the human mind, including observation,
  evaluation, judgment, and opinion. A claim to a mental process performed on a generic
  computer, or with a computer as a tool, is still a mental process. A step that cannot
  practically be performed in the mind (for example one that needs manipulating signals at
  a scale or speed no human could) is not.

**Laws of nature and natural phenomena (MPEP § 2106.04(b))**, including products of
nature. For a nature-based product, apply the markedly-different-characteristics analysis
(MPEP § 2106.04(c)): compare structure, function, and other properties to the closest
naturally occurring counterpart.

Do not label something an abstract idea unless it fits one of these groupings. A tentative
abstract idea outside the groupings needs Technology Center Director approval
(MPEP § 2106.04(a)(3)); flag it as unusual.

If no exception is recited, **the claim is eligible**. Stop and report.

## Step 2A Prong Two: Is the exception integrated into a practical application? (MPEP § 2106.04(d))

1. Identify every **additional element**: each limitation beyond the exception itself.
2. Evaluate those elements individually and in combination, against the claim as a whole.

Considerations that show integration:

- An improvement in the functioning of a computer or to another technology or technical
  field (MPEP § 2106.04(d)(1), § 2106.05(a)). Check that the specification describes the
  improvement in enough detail and that the claim reflects it. The improvement cannot come
  from the exception alone.
- A particular treatment or prophylaxis for a disease or medical condition (MPEP § 2106.04(d)(2)).
- Applying or using the exception with, or in conjunction with, a particular machine or
  manufacture that is integral to the claim (MPEP § 2106.05(b)).
- Effecting a transformation or reduction of a particular article to a different state or
  thing (MPEP § 2106.05(c)).
- Applying or using the exception in some other meaningful way beyond generally linking it
  to a particular technological environment (MPEP § 2106.05(e)).

Considerations that do not show integration:

- Mere instructions to apply the exception ("apply it"), or using a computer as a tool to
  perform it (MPEP § 2106.05(f)).
- Insignificant extra-solution activity, such as mere data gathering or output
  (MPEP § 2106.05(g)).
- Generally linking the exception to a particular technological environment or field of use
  (MPEP § 2106.05(h)).

Do not weigh whether the additional elements are well-understood, routine, or conventional
at this prong; that belongs to Step 2B.

If the exception is integrated into a practical application, **the claim is eligible**
(not "directed to" the exception). Stop and report.

## Step 2B: Does the claim recite significantly more? (MPEP § 2106.05)

Evaluate the additional elements, individually and as an ordered combination, for an
inventive concept that amounts to significantly more than the exception:

- Re-evaluate the Prong Two considerations (improvement, particular machine,
  transformation, meaningful limits).
- Ask whether any additional element, or the combination, is **more than well-understood,
  routine, conventional activity** in the field (MPEP § 2106.05(d)). Under the *Berkheimer*
  memorandum, a WURC finding needs support from one of: an express statement in the
  specification or by the applicant; a court decision listed in MPEP § 2106.05(d)(II); a
  publication showing the element is WURC; or official notice of WURC. If you have none of
  these for an element, say the WURC finding cannot be supported on this record.
- An unconventional, non-generic arrangement of known elements can supply an inventive
  concept (*BASCOM*).

If an inventive concept is present, **the claim is eligible**. If not, **the claim is not eligible**.

## Output

```markdown
## § 101 Eligibility Analysis

### Claims and BRI
[claim text with labeled limitations; key constructions]

### Claim [n]
| Step | Question | Finding | Basis (claim language, spec, MPEP) |
|---|---|---|---|
| 1 | Statutory category? Utility? | Process; specific and substantial utility | MPEP 2106.03, 2107 |
| 2A-1 | Judicial exception recited? | Yes: mental process, limitations [b]-[c] | MPEP 2106.04(a)(2)(III) |
| 2A-2 | Integrated into a practical application? | No: generic processor = apply it | MPEP 2106.05(f) |
| 2B | Significantly more? | No: [element] WURC per spec ¶ [00xx] | MPEP 2106.05(d); Berkheimer |

**Conclusion: ELIGIBLE / NOT ELIGIBLE** (and at which step)

### Dependent claims
[only those whose additional elements change the result, and why]

### Strongest applicant arguments and amendment options
[e.g., recite the technical improvement described at spec ¶ [x]; tie the computation to a
particular control of a machine; add a particular treatment step. Note the spec support needed.]

### Other issues noted (not part of the § 101 analysis)
[§ 102/103/112 observations, kept separate per MPEP 2103]
```

## Rules

- Quote the claim language behind every finding and cite the MPEP section.
- Each conclusion must name the step at which the analysis ended.
- Do not invent case law, guidance, or examples. If you mention a USPTO eligibility example
  or a case, describe it only as far as you are confident, and mark anything uncertain `[VERIFY]`.
- USPTO eligibility guidance changes over time. If the user mentions newer guidance or a
  recent memorandum, ask them to paste it and apply it over this framework.
- This is an advisory analysis, not a legal opinion.
