# RegLens

**Ask EU credit risk regulation a question and get an answer you can check:** every claim
cites the article or paragraph it comes from, says whether that source is law, a supervisory
expectation or an interpretation, and states the "as of" date of the texts. When the corpus
does not support an answer, RegLens says so instead of guessing.

Built for credit risk modellers and validators working with the IRB approach, the standardised
approach, credit risk mitigation and the definition of default.

There is no hosted demo; run it locally (below).

Next steps: [roadmap](docs/ROADMAP.md). Development history: [archived handoff](docs/archive/HANDOFF-2026-11-14.md).

> **Disclaimer.** Personal open-source project. Not affiliated with any employer, supervisor or
> regulator. Not legal or regulatory advice. Always check the official texts.

## What an answer looks like

> **What PD input floors apply to retail exposures under CRR3?**
>
> For retail exposures, the PD used as an input to the risk-weighted exposure amount and
> expected loss formulae is the higher of the one-year PD of the grade or pool and the
> applicable PD input floor [1]:
>
> - **0,1 %** for QRRE revolvers [1]
> - **0,05 %** for retail exposures that are not QRRE revolvers [1]
>
> Where an exposure is covered by an eligible guarantee from a central government, central bank
> or the ECB, the floor does not apply to the covered part [2].
>
> *Answered 31 Oct 2026 from: CRR consolidated version of 26 Jun 2026*
>
> [1] CRR Art. 163(1) — law · [2] CRR Art. 159a — law · Mechanical citation checks: 4/4 claims passed

Try questions like:

- *Can a bank use own LGD estimates for a large corporate under A-IRB?*
- *How long is the probation period after a distressed restructuring?*
- *What happens to downturn LGD if no downturn can be observed in the bank's data?*
- *Which output floor factor applies in 2026?*
- *Does the ECB guide to internal models apply to less significant institutions?*

## What it covers

| Source | Legal level |
|---|---|
| CRR (Regulation (EU) No 575/2013), consolidated version including CRR3: definitions, own funds requirement and output floor, standardised approach, IRB approach, credit risk mitigation | law |
| RTS on IRB assessment methodology, default materiality threshold, economic downturn | law (RTS) |
| EBA Guidelines on definition of default, PD/LGD estimation, downturn LGD, CRM for A-IRB, loan origination and monitoring | EBA guideline |
| EBA Single Rulebook Q&A on CRR credit risk (243 final Q&As) | EBA Q&A |
| ECB guide to internal models (overarching principles, credit risk); ECB validation reporting instructions | ECB supervisory expectation |

English only, public sources only. Not covered: market risk, counterparty credit risk,
operational risk, securitisation, liquidity, leverage, IFRS 9, national rules.

## How it works

1. **Ingestion from official sources:** the law via the EU Publications Office API (consolidated
   version in force), guidelines and the ECB guide via Docling. Every chunk is one legal unit
   (article paragraph, point, guideline paragraph, Q&A) labelled with its place in the
   hierarchy, e.g. `CRR › Part Three › Title II › Chapter 3 › Art. 178(1)`.
2. **Retrieval:** keyword (Postgres full-text) + embeddings (BGE-M3) fused, reranked by a cross-encoder, with
   a practitioner glossary ("A-IRB", "DoD", "MoC" → the regulation's own wording). All local.
3. **Routing:** a small model decides whether the question needs one lookup or several
   provisions. Simple questions get a single grounded answer; multi-step questions go to an
   **agent** that searches, follows cross-references and reads definitions and EBA Q&As
   (bounded: at most 10 tool calls). A quick answer that reports missing information is retried
   with the agent.
4. **Checking:** code verifies that every claim cites a passage it was given and that its numbers
   appear in that passage, before you see the answer.

The corpus tools are also available as an **MCP server**, so Claude Desktop or any MCP client
can query the regulation directly. Design choices and evidence: [docs/DESIGN.md](docs/DESIGN.md).

## How well it works

Measured on 120 golden questions, drafted with an LLM and checked and corrected against the
source texts by a credit risk practitioner, graded by an LLM judge against the expert answers
([first 80](docs/results/golden-phase3.md), [40 harder ones](docs/results/golden-120.md)):

| 104 in-scope questions | |
|---|---|
| Correctness (fully / partly / wrong) | **0.89** (82 / 22 / **0**) |
| Citation recall (expected sources cited) | 0.89 |
| Claims passing the mechanical citation checks¹ | 0.99 |
| Out-of-scope questions declined | 15 / 16 |

¹ Code checks that each claim cites a passage it was given, that its numbers appear in that
passage, and that claims labelled law cite law. It does not check that the passage supports the
meaning of the claim; correctness above is graded separately against expert answers.

These 120-question figures were measured before the 8 November 2026 review fixes (stricter
citation rules, structured citation metrics, reproducible run manifests). After the first round
of fixes, and before the second-review fixes (window-level evidence checks, not yet
re-measured), the 30-question smoke set was re-measured from a run manifest
(`20261108-151941-routed-phase0`):
correctness **0.90** on 25 in-scope questions (20 fully / 5 partly / **0** wrong), 5/5 out of
scope declined, citation recall 0.87, mechanical checks passed 0.97. Four judge verdicts are
flagged as internally inconsistent and await a hand check. The research agent now
reads more before answering, so a deep answer costs 60–180k tokens; a full 120-question
re-measure is pending a cost reduction ([review plan](docs/REVIEW-PLAN.md)).

Multi-step questions are where the research agent earns its cost. On the 11 newest multi-hop
questions, a single retrieval pass scores 0.59 and the routed agent 0.86. See
[the agent results](docs/results/agent-phase3.md).

## Also included: policy gap analysis

A second use case, shown on a **synthetic** Model Validation Policy of a fictitious bank: an
obligation register of 752 atomic obligations extracted from the regulation (each with a
verified quote), matched against the policy clause by clause into a coverage matrix (covered /
partial / missing / contradicted) with evidence. It finds all 15 deficiencies planted in the
policy; see [the results and caveats](docs/results/gap-phase4.md).

## Also included: model risk management framework

A [model risk management framework](docs/mrm-framework/model-risk-management-framework.md) for credit
risk models, written as a bank policy and based on EU rules as of 1 January 2027
([Word version](docs/mrm-framework/model-risk-management-framework.docx)). It covers governance, the
model lifecycle, reporting, and specific standards for IRB, IFRS 9, scoring, collateral valuation,
ICAAP and AI models. Each requirement is labelled as law, supervisory expectation or the framework's
own standard, and can be traced to its source in the
[requirements register](docs/mrm-framework/requirements-register.md).

It is a generic **draft for expert review**, written with AI assistance. A script checks that every
cited provision exists; interpretation and illustrative thresholds need your own review. Its additional
sources are kept in a [separate list](docs/mrm-framework/sources.yaml) and are not part of the Q&A.

## Run it locally

**The regulatory texts are not in this repository.** You download them from the official EU, EBA and
ECB websites and build the search index on your own computer. This is done once, uses no LLM tokens,
and takes about an hour or more, most of it waiting for the EBA Q&A pages.

### Before you start

| You need | Why |
|---|---|
| [Git](https://git-scm.com/) and [uv](https://docs.astral.sh/uv/) | Get the code and install Python packages (Python 3.12 or later) |
| [Docker](https://www.docker.com/) | Runs the Postgres database |
| About 20 GB of free disk space | Python packages 5 GB, local models 7 GB, the rest for Docker, the web UI and data |
| NVIDIA GPU (recommended) | Embeddings and reranking run locally. Developed on 8 GB of GPU memory; a CPU works but is much slower |
| [Claude Code](https://code.claude.com/docs) logged in to a Claude subscription, **or** an Anthropic API key | Writes the answers. Not needed to build the index or to search |
| [Node.js](https://nodejs.org/) 20.9 or later | Only for the web UI |

Developed on Windows 10.

### Install and build the data

```bash
git clone https://github.com/chataignesy/reglens.git
cd reglens
uv sync --extra ml --extra db --extra api --extra mcp  # Docling, BGE-M3, Postgres client, API, MCP
docker compose up -d                                   # Postgres + pgvector on 127.0.0.1:5433
uv run reglens download                                # official texts, about 45 minutes
uv run reglens parse                                   # split into articles and paragraphs
uv run reglens index                                   # compute embeddings and publish the index
```

- **The download is slow on purpose.** The EBA site asks for 10 seconds between requests, and there
  are about 260 Q&A pages. If it stops, run the same command again: it continues where it left off.
- **You get the texts in force today.** To get the CRR version used for the results above, run
  `uv run reglens download --as-of 2026-10-27`. This fixes the version of consolidated EU law only;
  EBA and ECB documents are always the ones currently published.
- **`sources.lock.json` changes after a download.** It records the version, date and checksum of each
  file. That is expected.
- **The first `parse` and `index` also download the local models.**

Check that it works. The first command needs no LLM; the second uses your Claude subscription:

```bash
uv run reglens search "downturn LGD"
uv run reglens ask --route "Can a bank use own LGD estimates for a large corporate under A-IRB?"
```

With an API key instead of a subscription, use the web UI below and choose "Your API key".

### Start the web UI

Once the corpus is indexed (the steps above, done once), the following processes run the UI. Each
command goes in its own terminal and starts from the repository root.

1. **Database.** Docker Desktop must be running.

   ```bash
   docker compose up -d
   ```

2. **Inference and API.** For agent runs, start one shared GPU service in its own terminal:

   ```bash
   uv run uvicorn reglens.inference:app --host 127.0.0.1 --port 8001 --workers 1
   ```

   Set `REGLENS_INFERENCE_URL=http://127.0.0.1:8001` in the API terminal (PowerShell:
   `$env:REGLENS_INFERENCE_URL='http://127.0.0.1:8001'`). Agent subprocesses inherit this setting.
   Then start the **API** on http://localhost:8000. `/api/ready` reports actual model/database
   readiness; application startup alone does not establish model readiness. Without this setting,
   each process loads its own models, which is suitable only for simple single-process use.

   ```bash
   uv run uvicorn reglens.api.app:app --port 8000
   ```

3. **Web UI** on http://localhost:3000. Run `npm install` only the first time.

   ```bash
   cd web && npm install && npm run dev
   ```

Then open http://localhost:3000. If port 3000 is taken or reserved (on Windows, Docker/WSL can
reserve a range that includes it: `netsh int ipv4 show excludedportrange protocol=tcp`), run
`npm run dev -- -p 3200` instead; the API accepts the web UI on any `localhost` port.

Answers are generated with your **Claude subscription** (the `claude` CLI must be installed and
logged in), or with your **own Anthropic API key**: choose "Your API key" in the UI. The key
stays in the page's memory and goes, via your local RegLens API, only to the Anthropic API.
Quick answers take a few
seconds. Research-agent answers take up to a minute or two, with each step shown live.

To stop, press Ctrl+C in the API, inference-service and web terminals, then run `docker compose stop`.

More on the front end: [web/README.md](web/README.md). The earlier Streamlit UI still works as a fallback
(`uv sync --extra ui`, then `uv run streamlit run src/reglens/ui/app.py`).

**API key:** the web UI takes your own Anthropic API key. It stays in the page's memory (gone on
reload); with each question it goes from your browser to your local RegLens API, which passes it
to the Anthropic API and nowhere else. It is never logged or stored. A quick answer costs about 6k tokens;
an agent answer 40–90k.

**Evaluation:** `reglens eval-retrieval` (no LLM calls), `reglens eval-answers` and
`reglens judge` (dry run unless `--yes`; cached). Every LLM call is logged; `reglens usage`
reports tokens per phase, model and purpose. The whole project so far, development and
evaluation, used about 10.6M tokens (≈ €19 at API prices; 8 Nov 2026).

**Optional Codex subscription evaluation:** local development can select
`reglens --config config.codex.yaml ...` after `codex login` with ChatGPT. This uses
`gpt-6.1-sol` through the Codex CLI and the bounded RegLens research loop; the default
configuration remains Claude. No OpenAI API key is used. See the
[30-question comparison](docs/results/codex-claude-smoke30-2026-11-13.md) and
[initial three-question run](docs/review/CODEX-SUBSCRIPTION-FOLLOWUP-2026-11-13.md)
for results, usage and reproduction steps. The subsequent
[completeness fixes and focused runtime checks](docs/review/COMPLETENESS-FOLLOWUP-2026-11-13.md)
record the evidence-selection changes and remaining limitations. The subsequent
[full 118-question Codex benchmark](docs/results/codex-frozen118-2026-11-14.md) scored 86.4%
across 103 in-scope questions, with 15/15 out-of-scope refusals;
[review findings](docs/review/CODEX-FULL118-FINDINGS-2026-11-14.md) document the remaining gaps.
These are automated development-set scores. Codex API-equivalent prices are unconfigured;
unpriced ledger entries do not mean zero subscription usage or a zero-cost API run.

## Licence

MIT. The regulatory texts remain subject to their publishers' reuse terms (see `sources.yaml`).
