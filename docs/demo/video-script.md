# RegLens — demo video script (≈ 4–5 minutes)

For a screen recording of the local Next.js web UI, posted natively on LinkedIn. Answers are
generated live, so the wording will differ from run to run; the facts should not.

**Type every question on camera.** None of the demo questions is among the clickable examples or
the placeholder on the Ask page (`src/reglens/ui/content.py`, `web/src/components/ask/ask-view.tsx`),
so the demo does not look staged; keep it that way.

**The story.** A credit risk modeller's question is rarely answered by one article: the answer is
spread across the CRR, technical standards, EBA guidelines, Q&As and the ECB guide, and CRR3 has
just changed parts of it. Each scene shows one property that a general chatbot does not offer:

| Scene | Shows |
|---|---|
| 1 Opening | the problem: scattered, changing regulation; confident chatbots that invent articles |
| 2 Quick question | exact citations, legal-level labels, code checks on every citation and number |
| 3 Scenario: the defaulted retail obligor | multi-step reasoning, a bounded research agent, assumptions labelled *interpretation* |
| 4 Internal audit of IRB | one answer from two legal levels (CRR article + RTS), each sentence cited to its own source; sets up the close |
| 5 Out of scope | knowing what it does not know |
| 6 Close: policy gap analysis | the second use case, quoted evidence, a reviewer-ready matrix; result and disclaimer |

**Why these questions (picked 15 Nov 2026, scene 4 changed 18 Nov).** Each scored *fully correct*
(2/2) in all three saved runs on the frozen 118-question set (Claude 13 Nov full run and rerun,
Codex 14 Nov):

| Scene | Question ID | Evidence |
|---|---|---|
| 2 | `lgd-001` | 2/2 in all 3 runs and in all 3 smoke-30 gradings; always routed to *Quick*; correct in the 15 Nov dry run |
| 3 | `mh-002` | 2/2 in all 3 runs, always routed to the agent; correct in the 15 Nov dry run |
| 4 | `mh-017` | 2/2 in all 3 runs; all citation checks passed; answered in one pass in all 3; correct in the 18 Nov dry run (7/7 checks) |
| 5 | `oos-007` | declined in all 3 runs and in the 15 Nov dry run |

The earlier scene-2 question (*PD input floors for retail*, `pd-002`) scored only *partial* in two
of the three runs. Backups with the same record as the chosen questions: `pd-001` (*What is the PD
input floor for IRB corporate exposures under CRR3?*) for scene 2, `dod-014` (*When a company defaults, when should its owner also be considered in default?*)
for scene 4, `oos-009` (*When should a loan move to
stage 2 under IFRS 9?*) for scene 5.

## Before recording

1. Start four processes, each in its own terminal from the repository root (details in the
   README, *Start the web UI*):
   - database: `docker compose up -d`
   - shared inference (embedding model + reranker, one GPU owner; needed so research-agent
     subprocesses do not each load the models):
     `uv run uvicorn reglens.inference:app --host 127.0.0.1 --port 8001 --workers 1`
   - API, with `$env:REGLENS_INFERENCE_URL='http://127.0.0.1:8001'` set in that terminal:
     `uv run uvicorn reglens.api.app:app --port 8000`
   - web UI, in `web/`: `npm run dev` and open http://localhost:3000. If Windows has reserved
     port 3000 (`netsh int ipv4 show excludedportrange protocol=tcp`), use
     `npm run dev -- -p 4000` and open http://localhost:4000 (`reglens-web-demo` in
     `.claude/launch.json`).
2. **Warm up:** wait until http://localhost:8000/api/ready reports `"ready": true`, then ask one
   throwaway question (the first answer takes noticeably longer).
3. **Model access:** use "Local subscription", so no API key appears on screen. If you
   use your own key instead, enter it before you start recording. Leave *Legal application
   date* empty and institution type on *Any*: the current corpus has no verified date or SI/LSI
   metadata until it is re-indexed, so setting them shows "not verified" notes.
4. **Window:** browser at 1920×1080, zoom 110–125 % so text is readable on a phone; close other
   tabs; hide bookmarks and notifications (Windows: Focus assist on).
5. **Dry run** each question once; if an answer comes out weaker than usual, simply ask it again.
6. **Recorder:** OBS Studio (or Windows Game Bar, `Win + Alt + R`); record at 1080p, 30 fps.
   Record each scene separately and silently, then record the voice-over and lay it over the
   footage. The agent scenes take 30 s to 2 min; the voice-over below is written to fill most of
   that wait, so cut the footage to the length of the narration rather than the other way round.

## Scenes and voice-over

Spoken text is about 780 words: roughly 5 minutes at a calm pace (≈ 150 words a minute). To get
to about 4 minutes, shorten in this order: the "search runs locally" sentence of scene 2, the
"Keep this one in mind" sentence of scene 4 (and its pay-off in scene 6), the first two sentences of scene 6, and the last
paragraph of scene 3.

### 1. Opening — the problem (≈ 30 s)

**Show:** the RegLens Ask page, empty, with the disclaimer visible at the bottom. Slow zoom on the
subtitle line ("Every claim cites its article or paragraph…").

**Say:**
"If you build or validate credit risk models in the EU, a simple question rarely has a simple
source. The answer is spread across the CRR, its technical standards, EBA guidelines, Q&As and
the ECB guide to internal models: thousands of pages, cross-referencing each other, and CRR3 has
just rewritten parts of them.
A general chatbot will answer anyway, fluently, sometimes citing an article that says something
else, or one that doesn't exist.
RegLens is my attempt to do this properly: a personal, open-source assistant that answers only
from the regulation itself, and shows where every sentence comes from."

### 2. A quick question — trust, but verify (≈ 40 s)

**Answering:** Quick. **Type:** *What LGD input floors apply to retail exposures under CRR3?*

**Show:** the live steps (searched the corpus, drafting) → the answer: unsecured QRRE 50 %, other
retail 30 %; secured by residential property 5 %; other retail secured by financial collateral
0 %, receivables 10 %, immovable property 10 %, other physical collateral 15 % → click citation
badge 1 to open CRR Art. 164(4), labelled *law* → the "Answered … from: CRR consolidated version
of 26 Jun 2026" line → zoom on "Mechanical citation checks: 9/9 claims passed".

**Say:**
"Let's start with a simple one: the LGD input floors for retail under CRR3.
The search runs locally: an open-source embedding model and a reranker on my own machine pick
the most relevant paragraphs, and only then does Claude draft an answer from them.
Every floor in that table cites Article 164. Click a citation and you see the passage itself,
labelled law, as opposed to supervisory expectation or interpretation.
And before I see anything, plain code — not the model — checks that each claim cites a passage
it was actually given, and that every number in it appears in that passage. Nine out of nine.
That catches invented citations and invented numbers. It doesn't judge legal correctness; that is
still the expert's job."

### 3. Scenario one — the defaulted retail obligor (≈ 70 s)

**Answering:** Auto. **Type:** *In a jurisdiction where the competent authority set the retail
materiality threshold at EUR 100 and 1%, a retail obligor owes EUR 120 past due, which is 3% of
its exposure, for 95 days, then pays it off. Is it in default, and when can it return to
non-default?*

**Show:** the live timeline: "Needs several provisions: research agent", then each tool call as
it happens (in the dry run: a search for the materiality threshold, then one for the probation
period; the steps vary between runs). Speed up the wait 4–8× under the narration. Then the
answer: in default (both components exceeded, more than 90 days); return to non-default only
after at least three months' probation → scroll to an assumption labelled *interpretation* →
the checks line.

**Say:**
"Real questions look more like this one. A retail customer is EUR 120 past due — three percent
of the exposure — for 95 days, where the threshold is EUR 100 and one percent. Then it pays.
Is it in default, and when can it come back?
No single article answers that. So a small model first decides that the question needs several
provisions, and hands it to a research agent. You can watch it work the way an analyst would:
look up the materiality threshold, read the article, then go to the EBA guidelines for the
probation period. It has a hard limit on steps and tokens, so a question can't quietly turn
into an expensive one.
The answer: yes, it's in default — both parts of the threshold were exceeded for more than
ninety days — and it can only return after at least three months' probation.
Look at the labels. The ninety days is law. The probation period is the EBA's supervisory
expectation. And where the agent had to assume something the question didn't say, it says so,
and labels it interpretation, not law."

### 4. Scenario two — what internal audit must cover (≈ 45 s)

**Answering:** Auto. **Type:** *What must internal audit review for an IRB bank, how often, and
which functions' operations does the review cover?*

**Show:** the routing line (all three saved runs answered it in one pass, so expect *Quick*) →
the answer: at least annually, internal audit (or a comparable independent unit) reviews the
rating systems and their operations, including the credit function and the estimation of PD,
LGD, EL and conversion factors, and adherence to all applicable requirements (CRR Art. 191);
the IRB assessment RTS specify that the annual review covers all rating systems and the
operations of the credit risk control function, the credit approval process and the internal
validation function (RTS Art. 17(1)(a)) → in the Sources list, point at the three legal levels:
CRR Art. 191 *law*, RTS Art. 17(1) *law (RTS)*, ECB guide para. 61 *ECB supervisory expectation*
→ click the CRR badge, then the RTS badge → the checks line.

**Say:**
"Not every question needs an agent. Here's one a validator gets from auditors all the time:
what must internal audit review in an IRB bank, how often, and which functions?
The CRR gives the headline: at least once a year, internal audit reviews the rating systems and
how they're used. But the detail — which functions exactly — sits in a separate technical
standard, the RTS on how supervisors assess IRB models, and the ECB adds its own expectation on
top. RegLens pulls them into one answer — the credit risk control function, credit approval, and
the validation function itself — with each sentence cited to its own source, and each source
labelled: law, technical standard, or supervisory expectation.
Keep this one in mind — it comes back in a minute."

### 5. Knowing what it doesn't know (≈ 20 s)

**Answering:** Auto. **Type:** *What is the minimum leverage ratio requirement for EU banks?*

**Show:** the "not answered from the RegLens corpus" message.

**Say:**
"And when a question falls outside credit risk — here, the leverage ratio — it declines, even
though the article that sets the leverage ratio happens to be in its corpus. In model
validation, a confident wrong answer is worse than no answer."

### 6. Close — policy gap analysis (≈ 65 s)

**Show:** the **Policy gap analysis** page with **"Committed demo run (synthetic policy)"** selected
in the run picker (by default the page opens the newest *local* run) → the verdict counts and
"planted gaps found 100 %" → click the *partial* and *missing* cards to hide them (only
*contradicted* stays) and search *internal audit* → click the *contradicted* **CRR Art. 191** row
(policy clause §15.1; its ID, OB-0216, appears in the expanded detail):
the policy's §15.1 quote ("Internal Audit reviews the Model Validation team every three years…")
against Art. 191's at-least-annual review of the rating systems — the requirement from scene 4.
Five rows are contradicted by that one clause (also RTS Art. 9(1), 17(1) twice, ECB guide
para. 61); point at the count, open only OB-0216 → the Excel download with reviewer columns → end
on the matrix, then a title card with the repository link and the disclaimer. (Alternative row:
search *previously defaulted* for OB-0218, §7.4 one month vs the EBA guideline's three months,
which ties to scene 3 instead.)
**On-screen caption (required while the score is spoken):** "Frozen 118-question development
set, 14 Nov 2026 · answers by GPT-6.1 via the Codex CLI backend · automated LLM grading, not
independent review."

**Say:**
"Answering questions is half of the job. The other half is checking whether your own policies
actually cover the rules.
So RegLens turns the question around. From the regulation I extracted a register of 720
obligations relevant to model validation, and checked a model validation policy against it —
a synthetic one, for a fictitious bank. Every verdict — covered, partial, missing or
contradicted — quotes the policy clause it relies on, and code checks that the quote really is
in the policy.
I planted fifteen deficiencies in that policy. It found all fifteen. Remember internal audit?
The policy says audit reviews the validation team every three years. Article 191 says the rating
systems, at least once a year. RegLens flags it as contradicted — quoting the exact sentence of
the policy, next to the article — and the same clause breaks four more obligations from the RTS
and the ECB guide.
The output is a matrix for a reviewer to sign off — a first pass, not a final judgement.
On a reviewed set of 118 development questions, automated grading scores it 86 percent in scope,
and it declined all 15 out-of-scope ones.
RegLens is open source, built on a deliberately small budget; the link is below. It's a personal
project, not legal advice: always check the official texts."

**Note on the headline result (decided 15 Nov 2026: use the Codex runs for now).** Source: the
full Codex run on the frozen 118-question set ([results](../results/codex-frozen118-2026-11-14.md)):
86.4% mean in-scope score, 76 full / 26 partial / 1 wrong, 15/15 out-of-scope refusals. It is
the broadest Codex measurement; the routing14 (92.3%) and smoke30 runs cover far fewer
questions. The video itself shows Claude answering, so the caption must name the benchmark
model; the run predates the completeness fixes, and the set has been used for development.
Replace with a Claude measurement on the current code once one exists.

## Optional scene: MCP in Claude Desktop (≈ 30 s)
Add the RegLens MCP server to Claude Desktop (`uv run python -m reglens.agent.mcp_server`) and
ask Claude a question that uses the `search` and `get_article` tools. Only include it if the
setup is already working; the main video stands without it.

## Dry run — 15 Nov 2026 (merged code, Claude subscription, web UI)

All four services as above; web UI on a non-3000 port. Scene numbers below are from the earlier
script (old scene 3 = new scene 3, old scene 4 = new scene 5).

| Scene | Result | Time · tokens | Watch for |
|---|---|---|---|
| 2 Quick (old question, `pd-002`) | ✅ 0,05 % / 0,1 % QRRE revolvers; Art. 163(1) *law*; 4/4 checks passed | 18 s · 11k | Also added an Art. 159a guarantee exception with a hedging sentence; question since replaced by `lgd-001` |
| 2 Quick (`lgd-001`, re-run same day) | ✅ every Table 1 floor matches the reference; Art. 164(4), 164(4a), 161(6) *law*; 9/9 checks passed | ~20 s · 12k | Longer answer (application rules, Art. 159a guarantee carve-out, Art. 164(6)–(7) higher floors); all correct, so scroll slowly or zoom on the floor list in editing |
| 3 Auto | ✅ routed to agent; default yes (both components > threshold, 95 ≥ 90 days); return after ≥ 3 months, ECB reset; assumptions stated; 5/5 checks | 28 s · 29k | EBA GL para. 71(a)–(e) citations showed as raw `[…]` text, not badges; fixed afterwards (multi-digit bracket keys, `agent/run.py`), not yet re-run live |
| 5 Out of scope | ✅ declined; mentions Art. 92 also lists the leverage ratio | 16 s · ~17k | — |

## Dry run — 18 Nov 2026 (scene 4 and the close; same set-up, web UI on port 4000)

| Scene | Result | Time · tokens | Watch for |
|---|---|---|---|
| 4 Auto (`mh-017`) | ✅ routed to *Quick* ("one lookup is enough"); at least annually; rating systems and their operations incl. the credit function and PD/LGD/EL/CCF estimation (CRR Art. 191); credit risk control, credit approval and internal validation (RTS Art. 17(1)); sources CRR *law*, RTS *law (RTS)*, ECB guide para. 61 *supervisory expectation*; 7/7 checks | ~27 s · 12.6k | Adds a short "Purpose and focus" paragraph from RTS recital 12; correct, no need to cut |
| 6 Gap close | ✅ committed demo run: search *internal audit* → *contradicted* CRR Art. 191 row, clause §15.1; expanded detail shows the reason, the policy quote and "OB-0216 · topic internal-audit"; "Planted gaps found: 100 % of 15 … contradicted 5/5" | — (no LLM) | The page opens on the newest *local* run; switch the run picker first. Hide *partial* and *missing* before searching, otherwise the contradicted row sits between missing ones |

### Earlier scene 4 candidate (dropped)

| Scene | Result | Time · tokens | Watch for |
|---|---|---|---|
| 4 Auto (`mh-020`) | ✅ core answer correct: insurer is a financial sector entity (Art. 4(1)(27)); Art. 151(8) requires Art. 161(1) LGD and SA-CCFs; 45 % senior unsecured; 6/6 checks; all sources *law*; one CCF point labelled *interpretation* | ~50 s · 151k | Agent used its full 10-call budget: the timeline lists 13 steps, the last ones "→ 0 passages" (the tools stop serving data after 10 calls), which on screen looks like it ignored "up to 10 tool calls". The answer hedges ("I did not read the Chapter 2 CCF values…") and the completeness line is amber. Re-ask for a tighter run, or narrate the cap ("after ten calls the tools stop answering") |

Dropped after this run; scene 4 is now `mh-017` (a downturn LGD question, `mh-024`, was also considered and dropped).

The "Semantic evidence assessment" and "Research checks still unresolved" status lines that
appeared under each answer have since been removed from the web UI (15 Nov 2026).

## After recording

- Add captions (most LinkedIn viewers watch muted); proofread CRR3, QRRE, LGD, A-IRB, EBA, ECB.
- Keep the disclaimer visible in scene 1, on the end card and in the post text.
- Link the GitHub repository in the post once it is public.
