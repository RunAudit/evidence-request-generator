# Evidence Request Generator: DORA and ISO 27001

A free tool for IS auditors. Pick DORA, ISO/IEC 27001:2022 or both, choose the scope areas, set the audit period, and get a deduplicated evidence request list. Each line is mapped to the DORA articles and ISO 27001 controls it covers, ready to paste into your request tracker or PBC list.

**Use it online:** https://runaudit.github.io/evidence-request-generator/

Built by [Run Audit](https://runaudit.ai/), an AI-assisted IS audit platform. This tool covers what to ask for; Run Audit handles what comes back.

## What you get

- **57 evidence requests** across 12 areas: governance, assets, identity and access, protection, change and vulnerabilities, monitoring, incidents, continuity, resilience testing, ICT third-party risk, people, and secure development.
- **One request, many controls.** Each line says which DORA articles and ISO 27001 controls it evidences, so you ask once instead of once per framework.
- **Auditor notes** on what to check when the evidence arrives.
- **Suggested owner and period** for each request, filled in from your audit dates.
- **Export** to Excel (copy and paste) or CSV, with columns for date requested, date due, status and client comments.

## The data

The request list lives in [`data/requests.json`](data/requests.json) and is generated from [`build_data.py`](build_data.py). Reuse it in your own tools under the MIT licence.

Each request has:

| Field | Meaning |
|---|---|
| `id` | Stable ID, e.g. `CHG-02` |
| `domain` | Scope area code |
| `request` | What to ask the client for |
| `note` | What the auditor should check |
| `type` | Policy, Population, Sample, Report, Record or Configuration |
| `owner` | Suggested client owner |
| `timing` | As at period end, covering the audit period, current version, etc. |
| `dora` | DORA references, e.g. `9(4)(e)` |
| `iso` | ISO/IEC 27001:2022 Annex A control or clause (`Cl.`) identifiers |

## Important notes

- **DORA** references are to Regulation (EU) 2022/2554 (level 1 text). The RTS on the ICT risk management framework (Delegated Regulation (EU) 2024/1774) adds detail that this version does not yet map.
- **ISO/IEC 27001:2022** is referenced by control and clause number only, with our own short labels. No ISO text is reproduced. You need your own copy of the standard.
- This is a starting point for audit planning, not legal advice. Tailor it to the entity, its size, proportionality and the applicable technical standards.

## Corrections and contributions

Found a wrong mapping or a missing request? Open an issue or a pull request against `build_data.py`. Every change should explain the reference it relies on.

## Run it locally

```
python3 build_data.py   # regenerate data/requests.json
python3 build.py        # rebuild index.html with the data embedded
```

Then open `index.html` in a browser. No server or dependencies needed.

## Licence

MIT. See [LICENSE](LICENSE).

Also from Run Audit: [NIS2 Scope Checker](https://github.com/RunAudit/nis2-scope-checker).
