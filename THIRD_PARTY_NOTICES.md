# Third-party notices

The repository's own files are under the MIT License in [`LICENSE`](LICENSE). Five skill
folders contain code and text from other projects. Each keeps its original license file,
and that license, not the root `LICENSE`, applies to the folder.

| Folder | Source (commit) | License | License file |
|---|---|---|---|
| `skills/patent-novelty-check/` | [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) (`0a6382c`) | MIT, Copyright (c) 2026 wanshuiyin | [`LICENSE`](skills/patent-novelty-check/LICENSE) |
| `skills/patent-review/` | same | MIT, Copyright (c) 2026 wanshuiyin | [`LICENSE`](skills/patent-review/LICENSE) |
| `skills/prior-art-search/` | same | MIT, Copyright (c) 2026 wanshuiyin | [`LICENSE`](skills/prior-art-search/LICENSE) |
| `skills/patent-claims-analyzer/` | [RobThePCGuy/Claude-Patent-Creator](https://github.com/RobThePCGuy/Claude-Patent-Creator) (`23e5349`) | MIT, Copyright (c) 2025 Rob Adams Jr | [`LICENSE`](skills/patent-claims-analyzer/LICENSE) |
| `skills/patent-101-102-103-evaluator/` | [borghei/Claude-Skills](https://github.com/borghei/Claude-Skills) `research/patent` (`0337fda`) | **MIT with the Commons Clause License Condition v1.0** | [`LICENSE`](skills/patent-101-102-103-evaluator/LICENSE) |

## About the Commons Clause folder

`skills/patent-101-102-103-evaluator/` is not under a plain open-source license. The Commons
Clause adds a condition to MIT: you may use, copy, modify, and share it, but you may not
**sell** it, which includes selling a product or service whose value comes mainly from it
(including fees for hosting, consulting, or support related to it). It is not an OSI-approved open-source
license. Its license file is the authoritative text. As that license requires, its Commons Clause
notice is reproduced here:

```text
Commons Clause License Condition v1.0 + MIT

The Software is provided to you by the Licensor under the License, as
defined below, subject to the following condition.

Without limiting other conditions in the License, the grant of rights under
the License will not include, and the License does not grant to you, the
right to Sell the Software.

For purposes of the foregoing, "Sell" means practicing any or all of the
rights granted to you under the License to provide to third parties, for a
fee or other consideration (including without limitation fees for hosting or
consulting/support services related to the Software), a product or service
whose value derives, entirely or substantially, from the functionality of
the Software. Any license notice or attribution required by the License must
also include this Commons Clause License Condition notice.

Software: Claude Skills Library
License: MIT
Licensor: Amin Borghei (borghei)
```

If you need everything here under a plain open-source license (for example, to include it in
a paid product), remove that folder; the other eight skills do not depend on it.
In SPDX terms the repository as a whole is `MIT AND LicenseRef-MIT-Commons-Clause`.
