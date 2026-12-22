# OpenPolicy India

**An open, practical toolkit for transparent public policy analysis, teaching and research.**

OpenPolicy India helps students, researchers, educators and civil society practitioners translate evidence into structured policy choices and monitoring plans. Its initial focus is Indian governance; the methods can be adapted to other contexts.

## Why this project?

Policy resources and datasets are often dispersed across portals and reports. Learners may understand policy concepts but have limited access to practical, reusable tools for documenting evidence, comparing options, examining equity and tracking implementation. OpenPolicy India aims to fill that gap with approachable, reproducible, openly licensed resources.

## What works today (v0.1.0)

| Module | Use it to |
| --- | --- |
| [Interactive policy lab](docs/index.html) | Compare alternatives with a weighted decision matrix; examine the effect of different priorities; assess progress towards a target. |
| [Python toolkit](openpolicy/) | Validate CSV inputs, calculate policy-option scores and monitor indicators from the command line. |
| [Research templates](templates/) | Frame a problem, record evidence, map stakeholders, write a brief, and plan monitoring and evaluation. |
| [Learning guides](guides/) | Follow a transparent analysis workflow, find Indian data sources and understand limitations. |
| [Worked cases](case-studies/) | Practise with fictional municipal flood resilience and education service delivery scenarios. |
| [Sample datasets](data/) | Run the software using explicitly synthetic examples. |

## Start without programming

Download the repository, extract it and open `docs/index.html` in a modern browser. No account, server, network connection or API key is required. Edit the inputs, compare the results, and download a CSV of your weighted assessment. The browser tool does not transmit or store your entries.

If hosting this project using GitHub Pages, select the main branch and `/docs` as the publishing folder in the repository's Pages settings.

## Start with Python

Python 3.10 or later is recommended. There are no third-party dependencies. From the repository root:

```sh
python -m openpolicy score --criteria data/criteria.csv --scores data/option_scores.csv
python -m openpolicy monitor --input data/indicators.csv
python -m unittest discover -s tests -v
```

If you have Node.js 18 or later, run `node tests/test_lab.mjs` for the browser lab’s logic and event-handler tests (DOM mock; real-browser checks are separate).

Save machine-readable results using `--format csv --output results.csv` on either command. See [input specifications](data/README.md) and the [methodology](guides/methodology.md).

## A suggested learning workflow

1. Define the problem and the affected population using the [problem statement](templates/problem-statement.md).
2. Build an evidence inventory, distinguish observed data from assumptions, and record uncertainties.
3. Consult affected groups and identify implementation responsibilities.
4. Compare options using the decision matrix. Treat weights and scores as explicit judgments, not objective facts.
5. Re-run the comparison with alternative weights and document any change in ranking.
6. Develop an implementation and evaluation plan with baselines, targets and accountable owners.
7. Publish a short policy brief with limitations and reproducible inputs (never confidential data).

## Scope and limitations

- This is an initial open-source release, not an official government platform, institutional endorsement, or professional policy recommendation.
- All included datasets and cases are fictional and for learning only. They are not evidence about real jurisdictions.
- Weighted scores support deliberation; they do not establish causal impact or determine the objectively best policy. Rights, legal duties and minimum feasibility constraints must be checked separately.
- Monitoring ratios are descriptive, not evidence of attribution. They may exceed 100% or be negative; a baseline equal to its target has no defined progress ratio.
- No external adoption, downloads, citations or active contributing community have been established at initial release. See [impact tracking](guides/impact-tracking.md).

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md). Useful contributions include new openly licensed teaching cases, improved tests, accessibility fixes, local-language documentation and evidence-source corrections. See [ROADMAP.md](ROADMAP.md).

## Attribution and licence

Original code and documentation are available under the [MIT License](LICENSE). Example data are synthetic and covered by the same licence. External resources are linked, not republished; their respective terms apply. Please cite the release you use (see [CITATION.cff](CITATION.cff)).

Project maintainer: Pruthviraj Kamble, educator and research scholar. The project is independent and does not imply endorsement by an employer or affiliated institution.
