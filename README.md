# patent-examiner-skills

Six Claude skills for **patent examination**: 35 U.S.C. § 101 eligibility, §§ 102/103
novelty and obviousness, § 112 claim compliance, and prior-art search. Patent drafting,
invention mining, and paper-writing workflows are left out on purpose.

Every skill runs in standalone Claude Chat (claude.ai). None needs Cowork, an MCP server,
another model, or an API key. Claude does the analysis itself on the claims, specification,
and references you upload or paste.

## The skills

| Skill | What it does |
|---|---|
| [`section-101-eligibility`](skills/section-101-eligibility/SKILL.md) | MPEP § 2106 *Alice/Mayo* analysis: Step 1 category and utility, Step 2A Prong One judicial exception, Prong Two practical application, Step 2B significantly more. Keeps § 101 separate from §§ 102/103/112 (MPEP § 2103). |
| [`patent-novelty-check`](skills/patent-novelty-check/SKILL.md) | § 102 anticipation matrix (element by element, with pinpoint citations) and § 103 *Graham*/*KSR* obviousness analysis over the references you provide, with a second-examiner self-check. |
| [`patent-101-102-103-evaluator`](skills/patent-101-102-103-evaluator/SKILL.md) | Overall patentability scoring across §§ 101, 102, 103, and 112, claim mapping, and search planning, with three stdlib Python scripts (scorer, search planner, landscape mapper). |
| [`patent-review`](skills/patent-review/SKILL.md) | Full mock office action on claims and specification (§§ 101, 102, 103, 112(a), 112(b)), then a second round that re-examines amendments. |
| [`patent-claims-analyzer`](skills/patent-claims-analyzer/SKILL.md) | § 112 audit: antecedent basis, definiteness, dependency, § 112(d), and § 112(f) triggers, with an optional bundled Python checker. |
| [`prior-art-search`](skills/prior-art-search/SKILL.md) | CPC/IPC-guided patent and non-patent literature search. Uses Claude's web search when it is on; otherwise gives you ready-to-run queries and analyzes the results you paste. |

A typical flow: `prior-art-search`, then `patent-novelty-check`, `section-101-eligibility`,
and `patent-claims-analyzer`, then `patent-review` for the combined office action.

## Install on claude.ai

1. Turn on **Code execution and file creation** in Settings → Capabilities (skills need it).
2. Download the ZIPs from the [latest release](../../releases/latest): one per skill, or
   `patent-examiner-skills-all.zip` for all six folders.
3. In Settings → Capabilities → Skills, choose **Upload skill** and upload one skill ZIP at
   a time. (If you downloaded the all-in-one ZIP, unzip it and zip each folder on its own first.)
4. Start a chat and ask, for example, "Run a § 101 analysis on these claims" with your
   claims pasted or attached.

To customize a skill, edit its `SKILL.md`, zip the folder (the folder itself must be at the
top of the ZIP, with `SKILL.md` directly inside it), and upload it again.

## Sources and licenses

Five skills are adapted from open-source repositories. Each of those folders keeps its
original `LICENSE` file.

| Skill | Source | License |
|---|---|---|
| `patent-novelty-check`, `patent-review`, `prior-art-search` | [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | MIT |
| `patent-claims-analyzer` | [RobThePCGuy/Claude-Patent-Creator](https://github.com/RobThePCGuy/Claude-Patent-Creator) (skill plus its `claims_analyzer.py` and `analyzer_base.py`) | MIT |
| `patent-101-102-103-evaluator` | [borghei/Claude-Skills](https://github.com/borghei/Claude-Skills) `research/patent` | MIT + Commons Clause (no selling) |
| `section-101-eligibility` | New in this repository | MIT |

Changes from the originals: external reviewer calls (`mcp__codex__codex` and similar), MCP
server and plugin paths, and Claude Code-only frontmatter keys were removed; the steps now
tell Claude to do the analysis in the conversation; frontmatter was reduced to `name`,
`description`, and `license`; and each skill was narrowed to examination work.

## Disclaimer

These skills produce advisory analysis for study, review, and practice. They are not legal
advice and not an official USPTO action. Check findings against the current MPEP and
USPTO guidance.
