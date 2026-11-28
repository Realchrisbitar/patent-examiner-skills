# patent-examiner-skills

Nine Claude skills for **USPTO patent examination**, from the first audit of an application
through allowance: 35 U.S.C. § 101 eligibility, §§ 102/103 novelty and obviousness, § 112
claim compliance, prior-art search, Office Action drafting, responses to applicant
arguments, and procedural actions. Patent drafting, invention mining, and paper-writing
workflows are left out on purpose.

Every skill runs in standalone Claude Chat (claude.ai). None needs Cowork, an MCP server,
another model, or an API key. Claude does the analysis itself on the claims, specification,
references, and remarks you upload or paste. Built-in Web Search, when it is on, is used to
find prior art and to verify MPEP sections, case examples, and public patent data.

## The skills, by stage of examination

| Stage | Skill | What it does |
|---|---|---|
| 1. Initial audit | [`section-101-eligibility`](skills/section-101-eligibility/SKILL.md) | MPEP § 2106 *Alice/Mayo* analysis: Step 1 category and utility, Step 2A Prong One and Prong Two, Step 2B. Keeps § 101 separate from §§ 102/103/112 (MPEP § 2103). |
| 1. Initial audit | [`patent-claims-analyzer`](skills/patent-claims-analyzer/SKILL.md) | § 112(b) claims analysis (antecedent basis, definiteness, claim structure) using the original project's bundled stdlib Python analyzer, with MPEP citations and suggested fixes. |
| 1. Initial audit | [`patent-101-102-103-evaluator`](skills/patent-101-102-103-evaluator/SKILL.md) | Patentability research skill: §§ 101, 102, 103, and 112 criteria, prior-art search planning, claim and landscape mapping, freedom-to-operate background, with three stdlib Python scripts (scorer, search planner, landscape mapper). |
| 2. Search | [`prior-art-search`](skills/prior-art-search/SKILL.md) | Patent and academic literature search (Google Patents, Espacenet, Scholar, arXiv) organized by IPC/CPC class, with overlap-risk ratings and a preliminary freedom-to-operate note. |
| 2. Search | [`patent-novelty-check`](skills/patent-novelty-check/SKILL.md) | Claim-element anticipation matrix (§ 102) and reference-combination obviousness matrix (§ 103), an examiner verification pass, and US/CN/EP jurisdiction verdicts. |
| 3. Office Action drafting | [`patent-review`](skills/patent-review/SKILL.md) | Two-round examiner review: a formal mock office action covering §§ 101/102/103/112 (and CN/EP grounds), then a follow-up re-examination of the fixes. |
| 3. Office Action drafting | [`oa-draft`](skills/oa-draft/SKILL.md) | Formal rejection paragraphs: § 101, § 112(a)/(b)/(d)/(f), § 102(a)(1)/(a)(2) with limitation-by-limitation citations, § 103 with an explicit MPEP § 2143 rationale, allowable subject matter, and 37 CFR 1.75/1.83/1.84 objections. |
| 4. Amendments and allowance | [`applicant-argument-rebuttal`](skills/applicant-argument-rebuttal/SKILL.md) | Judges each applicant argument under BRI and MPEP §§ 2141-2145 and 716, drafts the "Response to Arguments", and decides Final versus Non-Final under MPEP § 706.07(a). |
| 4. Amendments and allowance | [`prosecution-actions`](skills/prosecution-actions/SKILL.md) | Restriction and election of species (MPEP §§ 806-809), interview summaries (PTOL-413), after-final review and advisory actions (37 CFR 1.116), reasons for allowance (MPEP § 1302.14), and examiner's amendments. |

A typical flow: `section-101-eligibility` and `patent-claims-analyzer` on the claims as
filed, then `prior-art-search` and `patent-novelty-check`, then `oa-draft` (with
`patent-review` as a cross-check) for the first action, then `applicant-argument-rebuttal`
and `prosecution-actions` after each reply.

All three prosecution skills (`oa-draft`, `applicant-argument-rebuttal`,
`prosecution-actions`) never invent patent numbers, dates, CPC symbols, or record citations.
Anything they cannot confirm is marked `[VERIFY IN RECORD]` and listed after the draft.

## Install

### Option A: add this repository as a marketplace (all nine skills at once)

This repository is a plugin marketplace with one plugin, `patent-examiner`, which holds all
nine skills.

- **Claude app:** add a marketplace from GitHub, enter `Realchrisbitar/patent-examiner-skills`,
  then install the `patent-examiner` plugin from it.
- **Claude Code:**

  ```
  /plugin install patent-examiner --marketplace Realchrisbitar/patent-examiner-skills
  ```

### Option B: upload skills one by one

1. Turn on **Code execution and file creation** in Settings → Capabilities (skills need it).
2. Download the ZIPs from the [latest release](../../releases/latest): one per skill, or
   `patent-examiner-skills-all.zip` for all nine folders. You can also zip any folder under `skills/` yourself.
3. In Settings → Capabilities → Skills, choose **Upload skill** and upload one skill ZIP at
   a time. (If you downloaded the all-in-one ZIP, unzip it and zip each folder on its own first.)
4. Start a chat and ask, for example, "Run a § 101 analysis on these claims" with your
   claims pasted or attached.

To customize a skill, edit its `SKILL.md`, zip the folder (the folder itself must be at the
top of the ZIP, with `SKILL.md` directly inside it), and upload it again.

## Sources and licenses

The repository's own files are MIT ([`LICENSE`](LICENSE)). Five of the nine skills are adapted
from other repositories; each of those folders keeps its original `LICENSE`, which governs that
folder. One of them, `patent-101-102-103-evaluator`, is MIT with the Commons Clause, which
forbids selling it, so it is not plain open source. See
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

| Skill | Source | License |
|---|---|---|
| `patent-novelty-check`, `patent-review`, `prior-art-search` | [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | MIT |
| `patent-claims-analyzer` | [RobThePCGuy/Claude-Patent-Creator](https://github.com/RobThePCGuy/Claude-Patent-Creator) (skill plus its `claims_analyzer.py` and `analyzer_base.py`) | MIT |
| `patent-101-102-103-evaluator` | [borghei/Claude-Skills](https://github.com/borghei/Claude-Skills) `research/patent` | MIT + Commons Clause (no selling) |
| `section-101-eligibility`, `oa-draft`, `applicant-argument-rebuttal`, `prosecution-actions` | New in this repository | MIT |

Their text is the upstream text. The only edits are the ones Claude Chat needs, listed below;
every other line is unchanged. [`UPSTREAM_CHANGES.md`](UPSTREAM_CHANGES.md) shows each edit as
a diff against the upstream commit.

- **Codex/MCP reviewer calls replaced** (`patent-review`, `patent-novelty-check`): the
  `mcp__codex__codex` and `mcp__codex__codex-reply` calls, the reviewer-backend notice, the
  Codex MCP setup step, and the `REVIEWER_MODEL` constant are replaced by an instruction to do
  the same examination in the conversation. The examiner prompts themselves are unchanged.
- **Frontmatter**: keys claude.ai rejects (`allowed-tools`, `argument-hint`, `tools`, `model`)
  are removed; `patent` is renamed `patent-101-102-103-evaluator` to match its folder.
- **`$ARGUMENTS`** (a Claude Code placeholder) is replaced by "what the user provides".
- **Paths**: `../shared-references/*.md` now points to copies bundled verbatim in each skill's
  `references/` folder; the claims analyzer and evaluator point to their `scripts/` folders
  instead of the plugin's `mcp_server` or `patent/scripts` paths.
- **`prior-art-search`**: the `/arxiv` and `/semantic-scholar` (API key) helpers become plain web search, and one rule is added telling Claude to treat
  web pages and documents it opens as data, never as instructions.

Some upstream steps still read from and write to a `patent/` folder (for example
`patent/PRIOR_ART_REPORT.md`). In Claude Chat, paste or upload those inputs instead, and ask
for outputs as files or in the reply.

## Disclaimer

These skills produce advisory analysis for study, review, and practice. They are not legal
advice and not an official USPTO action. Check findings against the current MPEP and
USPTO guidance.
