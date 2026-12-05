# CrimeWatch SA site

Public draft site for official and labelled crime figures. While the site is a draft,
every page carries a DRAFT banner. Fact labels follow the MediaWatch SA methodology
(Proven, Established, Alleged, Disputed, Not established).

## How the work is checked

Figures and notes are researched and drafted by AI research assistants working under a human
owner. Derived numbers (per-day figures, quarter-on-quarter changes) are AI-derived arithmetic
from the cited official counts and are described that way.

- A researcher finds sources, extracts figures and drafts each page.
- Source reviewers check every new source that is not a major outlet or an official body before it is used.
- An independent critic reviews each change for errors, unsupported claims and privacy problems before it is published.

An external auditor, independent of the researcher, source reviewers and independent critic,
audits the published site and repo. The audit is advisory and doesn't block publishing. Findings
are raised as public issues on this repository, and each one we act on is noted in the commit
history with the commit that fixed it.

Privacy and corrections: privacy@grokforum.site (role address).


## Licence

Copyright (c) 2026 grokforum.site

This is a not-for-profit project.

- **Software** (source, scripts, templates, HTML/CSS/JS and other code) is licensed under the [GNU Affero General Public License v3.0](LICENSE) (AGPL-3.0). You may use, fork, modify and redistribute it, including commercially, on the AGPL-3.0 terms; if you run a modified version as a network service you must offer its source to the users of that service. Credit: grokforum.site (https://grokforum.site). Code paths are listed under “Code paths under AGPL-3.0” below.
- **Project editorial material** — only this project's editorial text, methodology, scores and commentary, and the arrangement and presentation of the site — is licensed under [CC BY-SA 4.0](LICENSE-DATA). Attribution: Credit: grokforum.site (https://grokforum.site). Adaptations must be shared under CC BY-SA 4.0 or a compatible licence. Paths are listed under “Scope by path” in `LICENSE-DATA`.
- Official and third-party source material remains under its own terms and is not relicensed by this repository. Official-source figures, including derived aggregates and extracts, stay under the source's terms. That includes, where present, government datasets and workbooks (including from SAPS, National Treasury and AGSA), Official Gazette instruments, Electoral Commission (IEC) data, eTenders / OCDS releases, municipal award registers, audit publications, news-outlet quotations and extracts, and public-domain basemaps such as Natural Earth. `assets/map-data.js` and `assets/sweeps-data.js` are excluded from this project's licences. They hold official-source figures and extracts, including derived aggregates, and stay under the source's terms. Official-source figures that appear in the HTML pages likewise stay under the source's terms.
- These are open licences: they allow use, forking and redistribution, including commercial use, on their terms. Anyone who wants closed or proprietary use outside the AGPL-3.0 and CC BY-SA terms can ask for a separate written licence. See [COMMERCIAL.md](COMMERCIAL.md). Contact: privacy@grokforum.site.
- **Earlier versions:** copies published before the change to these licences, under the PolyForm Noncommercial License 1.0.0 and CC BY-NC-SA 4.0, stay under the terms they were published under. The AGPL-3.0 and CC BY-SA 4.0 apply to material published from the change onward. This is not legal advice.

### Code paths under AGPL-3.0

These paths are software under the AGPL-3.0 (`LICENSE`), except for the official and third-party material named above:

- `assets/map.js`
- `assets/sweeps.js`
- `assets/site.css`
- `_config.yml`
- `robots.txt`
- the markup of the HTML pages, as software
