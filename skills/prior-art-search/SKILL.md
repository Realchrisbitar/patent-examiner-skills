---
name: prior-art-search
description: Plan and run an examiner-style prior-art search for patent claims or an invention, using CPC and IPC classification plus keyword strategies across patent databases (Google Patents, Espacenet, USPTO, WIPO PATENTSCOPE, CNIPA) and non-patent literature, then rank references by overlap risk. Uses web search when it is available in the chat; otherwise produces ready-to-run search strings and analyzes results the user pastes. Use when the user asks for a prior art search, patent search, 现有技术检索 or 专利检索, or wants to find references against claims.
license: MIT (adapted from wanshuiyin/Auto-claude-code-research-in-sleep; see LICENSE)
---

# Prior-Art Search (CPC/IPC-Guided)

Find prior art relevant to the claims or invention the user provides, the way an examiner
builds a search. Read `references/prior-art-databases.md` in this skill folder for database
notes, classification structure, and the search-string templates.

## Inputs

1. Claims, or an invention description, uploaded or pasted by the user.
2. Effective filing (priority) date, if known: prior art is everything public before it.
3. Target jurisdiction(s); default US.
4. Any references already known.

## How searching works in Claude Chat

- **If a web search tool is available in this chat**, run the searches yourself: query
  Google Patents (`site:patents.google.com ...`), Espacenet, Google Scholar, and arXiv
  through it, and open result pages to read abstracts and claims.
- **If web search is not available**, do not pretend to search. Produce the complete search
  plan with copy-ready query strings for each database, ask the user to run them and paste
  or upload the results, then do Steps 4 to 6 on what they return.

No API key, MCP server, or external tool is required either way.

## Workflow

### Step 1: Extract search concepts

1. **Core inventive concept** in one or two sentences.
2. **Technical problem** solved.
3. **Key technical features**: 4 to 6 elements that define the claims (map them to claim
   elements if claims are given).
4. **Synonyms and variants** for each feature, including older terminology and terms used
   in other fields.
5. **Predicted CPC/IPC classes** (for example G06N 3/08, G06F 16/00), main group and
   subgroup, with a one-line reason for each.

### Step 2: Patent search

For each concept, combine keyword and classification searches:

- Keyword: `site:patents.google.com "feature A" "feature B"`, with synonyms joined by OR.
- Classification: CPC/IPC code combined with one or two key terms (catches translated
  documents that use other words).
- Assignee/inventor: known companies, universities, or researchers in the field.
- Citation chase: backward and forward citations of the closest hits.
- Family check: other family members of key hits (other languages, broader claims).

For each relevant patent, record title, number, filing and priority dates, publication date,
assignee, CPC/IPC codes, legal status if shown, and the passages that matter.

### Step 3: Non-patent literature

Search Google Scholar, arXiv, Semantic Scholar, and standards or product documentation for
the same concepts. Record authors, venue, year, and the key teaching. Non-patent literature
is valid prior art for both § 102 and § 103, and it is where searches most often fall short.

### Step 4: Classify each reference

- **Date check**: before or after the effective filing date? Note any § 102(b) grace-period issue.
- **Overlap risk**: HIGH (appears to disclose one or more claim elements), MEDIUM (related
  approach to the same problem), LOW (same field, different approach).
- **Role**: possible § 102 reference, possible § 103 primary or secondary reference, or background.

Group the references by technical approach or CPC class to show the landscape.

### Step 5: Preliminary blocking-patent note (optional)

If the user asks, flag in-force patents whose claims appear to cover the invention, and note
expired ones (still prior art, no longer enforceable). Say clearly that this is not a
freedom-to-operate opinion.

### Step 6: Output

```markdown
## Prior-Art Search Report

### Invention / claims searched
### Search strategy
- Concepts and synonyms
- CPC/IPC classes, with reasons
- Databases and exact query strings used (or to be run)
- Date range
### Patent references
| # | Number | Title | Priority / pub. date | Assignee | CPC/IPC | Key teaching (pinpoint) | Overlap risk | Role |
### Non-patent literature
| # | Citation / link | Title | Authors / venue | Year | Key teaching | Relevance | Role |
### Landscape by approach or class
### Search gaps and next steps
[classes or databases not covered, terms not tried, references to obtain in full text]
```

Feed the HIGH and MEDIUM references into the `patent-novelty-check` skill for the § 102/103 analysis.

## Rules

- Never fabricate patent numbers, titles, dates, or quotations. Mark anything you could not
  open and confirm as `[VERIFY]`.
- Search in English and in the target jurisdiction's language (for example Chinese for CN).
- Do not stop at keywords: classification searching catches synonyms and translations that
  keywords miss.
- Include expired patents and old publications; they remain prior art.
- Search only; do not draft or rewrite claims in this skill.
