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
| 1. Initial audit | [`patent-claims-analyzer`](skills/patent-claims-analyzer/SKILL.md) | § 112 audit: antecedent basis, definiteness, dependency, § 112(d), § 112(f) triggers, with an optional bundled Python checker. |
| 1. Initial audit | [`patent-101-102-103-evaluator`](skills/patent-101-102-103-evaluator/SKILL.md) | Overall patentability scoring across §§ 101, 102, 103, and 112, with three stdlib Python scripts (scorer, search planner, landscape mapper). |
| 2. Search | [`prior-art-search`](skills/prior-art-search/SKILL.md) | CPC/IPC-guided patent and non-patent literature search, ranked by overlap risk. |
| 2. Search | [`patent-novelty-check`](skills/patent-novelty-check/SKILL.md) | § 102 anticipation matrix with pinpoint citations and § 103 *Graham*/*KSR* analysis of the references found. |
| 3. Office Action drafting | [`patent-review`](skills/patent-review/SKILL.md) | Full mock office action review of claims and specification, with a follow-up round on amendments. |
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

## Install on claude.ai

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

Five of the nine skills are adapted from open-source repositories. Each of those folders keeps its
original `LICENSE` file.

| Skill | Source | License |
|---|---|---|
| `patent-novelty-check`, `patent-review`, `prior-art-search` | [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | MIT |
| `patent-claims-analyzer` | [RobThePCGuy/Claude-Patent-Creator](https://github.com/RobThePCGuy/Claude-Patent-Creator) (skill plus its `claims_analyzer.py` and `analyzer_base.py`) | MIT |
| `patent-101-102-103-evaluator` | [borghei/Claude-Skills](https://github.com/borghei/Claude-Skills) `research/patent` | MIT + Commons Clause (no selling) |
| `section-101-eligibility`, `oa-draft`, `applicant-argument-rebuttal`, `prosecution-actions` | New in this repository | MIT |

Changes from the originals: external reviewer calls (`mcp__codex__codex` and similar), MCP
server and plugin paths, and Claude Code-only frontmatter keys were removed; the steps now
tell Claude to do the analysis in the conversation; frontmatter was reduced to `name`,
`description`, and `license`; and each skill was narrowed to examination work.

## Disclaimer

These skills produce advisory analysis for study, review, and practice. They are not legal
advice and not an official USPTO action. Check findings against the current MPEP and
USPTO guidance.
