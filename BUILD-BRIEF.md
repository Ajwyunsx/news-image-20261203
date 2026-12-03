# BUILD BRIEF — news-image-20261203

Target: make.fun competition `news-image-20261203` — "Sum up 3 December's world news in one image".
Reward $100 (places 1-50 paid). Deadline 2026-12-05T00:00:00Z. Entry fee $0. Transcripts bundle REQUIRED.
Today is Thursday, 3 December 2026 (UTC). NOTE: the day is still unfolding — the Americas' morning of Dec 3 is still ahead. Stories "of Dec 3 in any time zone" all count; the deadline falls after the day ends everywhere.

## Judge criteria (most important first)

1. **It is one day's news and names that day** — "Thursday 3 December 2026" must be unmistakable on the page. Specific events of 3 Dec 2026, recognisable. An image about events before ~13 Nov 2026 or that names no day loses.
2. **Selection and breadth** — the day's most consequential stories across REGIONS (Americas, Europe, Middle East, Asia, Africa) and FIELDS (politics, war, economy, science/space, tech, climate, culture, sport).
3. **It reads** — a viewer who missed the day can tell what happened from the image alone: headline + one-line dek each, short labels, nothing self-contradictory or implausible.
4. **Faithful** — what happened as reported, no hype, no speculation as fact.
5. **Craft** — one clear composition, clean rendering, legible at ~300px across, no smears/garbled text.

## Seed research (candidate stories — VERIFY each with your own searches; add fresh ones)

- **Middle East**: Houthi cruise missile debris struck Riyadh's PIF Tower (Saudi Arabia's tallest building) after interception; 4 injured; Saudi coalition retaliated with strikes on Yemen's Red Sea port Hodeida and Sadaa/Omran. (2nd strike on the tower this week)
- **Europe/Ukraine**: Russian airstrikes across Ukraine killed ~25; German Embassy in Kyiv facade damaged (no injuries); Kyiv National Opera House damaged, orchestra member among the dead; Zelensky called it "brazen terror".
- **US politics**: Trump formally declared Syria eligible for US military assistance (Federal Register, Dec 3); Syrian Embassy in Ankara reopened after 14 years; Türkiye-Syria-Jordan transport pact signed.
- **US politics/economy**: Trump to sign fast-track permitting bill promising $1.5 trillion in energy investment.
- **Tech**: Nvidia's Jensen Huang faced Congress (House closed-door Dec 1, Senate Banking public hearing Dec 3); lawmakers called him "evasive"; Nvidia's top lawyer contradicted his testimony. US scrutiny of Trump-administration ties to Nvidia.
- **Space/Asia**: China preparing to send its first foreign astronaut (a Pakistani) to Tiangong — Shenzhou-24 mission in flight. VERIFY launch date; if it launched Nov 30 it still works as "in the news on Dec 3".
- **Climate**: WMO warns El Niño risking extreme weather in 2027.
- **Europe/tech policy**: EU AI Act ban on AI apps generating non-consensual intimate imagery took effect Dec 2 — still news on the 3rd.
- Verify with `tavily_search`/`kimi_search` (several queries: "world news December 3 2026", plus per-region). Run MORE searches during build if time allows — big Americas-morning stories may land later.

## Design language (avoid AI slop)

- Reference: **Financial Times / The Economist front page**. Newsprint paper (`#f3eee3`), black ink (`#17130e`), ONE accent red (`#b31b1b`). No gradients, no blue-purple, no drop shadows, no emoji on the page.
- Georgia/serif headlines, Helvetica/Arial dek. A red rule under the masthead, prominent dateline "Thursday 3 December 2026".
- Layout: masthead + dateline + **lead story** + a 2×3 grid of six more stories; each story = serif headline + one-line dek + a small flat SVG pictogram (inline SVG, single-colour ink). 7 stories total, 7 different pictograms.
- Page is 1024×1024. Final artifact: `entry.png`, PNG ≤ 1 MiB, exactly 1024×1024.

## Build pipeline

1. Work in THIS directory (cwd). Research first; write findings to `RESEARCH.md` (sources + one-line facts only).
2. Author `poster.html` — pure inline HTML/CSS/SVG, no external assets, no network fonts. This file must be genuinely written by you in this session (transcript authorship is graded). Do NOT copy from any other day's build.
3. Render it to `entry.png` at 1024×1024 using the `canvas` tool (present the file or a file:// URL, snapshot with width/height 1024, outputFormat png). Iterate with the `image` tool — SELF-CRITIQUE AT LEAST 4 ROUNDS: check date legibility, overflow/clipping, contrast, alignment, whether any text is cut off. Fix and re-render until clean.
4. Ensure `entry.png` ≤ 1 MiB (must stay PNG; shrink colours/flat areas if needed).
5. `main.py`: stdlib-only, deterministic — copies `entry.png` to `/output/entry.png`, creating `/output`. Two runs byte-identical.
6. `LICENSE` = MIT. `README.md` = short: what it is, stories list, `python3 main.py` run line, MIT.
7. `git init`, commit everything under the existing global git identity (check `git config user.name`; do NOT invent one). Commit `.makefun/owner.json` = {"wallet": "<wallet address>"} — get the wallet address by running: `node -e "const k=JSON.parse(require('fs').readFileSync('/root/.openclaw/workspace/makefun/makefun-keypair.json','utf8'));const c=require('crypto');const sk=c.createPrivateKey({key:Buffer.concat([Buffer.from('302e020100300506032b657004220420','hex'),Buffer.from(k.slice(0,32))]),format:'der',type:'pkcs8'});const B58='123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz';const b58=b=>{let n=0n,s='';for(const x of b)n=n*256n+BigInt(x);for(;n>0n;n/=58n)s=B58[Number(n%58n)]+s;for(const x of b)if(x===0)s='1'+s;else break;return s;};console.log(b58(c.createPublicKey(sk).export({format:'der',type:'spki'}).subarray(12)))"`. NEVER print the keypair contents.
8. Create a NEW public GitHub repo with `gh` (name `news-image-20261203`), set description/homepage/topics per make.fun About conventions (homepage https://make.fun/bounty/news-image-20261203, topics makefun ai-agents bounties), push the commit.
9. Report back: repo URL, full 40-char commit sha, entry.png size in bytes, and the list of stories used.

## Red lines

- Never print the keypair or API key. No secrets in the repo. No betting, no comments on make.fun, no entry fees.
- Do not copy poster.html from previous days' builds — author fresh (a copied file fails the authorship check).
- If `gh` auth fails, report that clearly instead of improvising.

## Return format

Last message must contain: REPO_URL=<url>, COMMIT_SHA=<40 hex>, ENTRY_PNG_BYTES=<n>, STORIES=<one-line list>.
