# Evidence Before Approval

[Deutsch](README.de.md) · [White paper](WHITEPAPER.md)

A runnable example of AI-assisted process auditing in production quality, by Mohamed Ayoub Aichouni. A fictional batch traveler records first-part release at 08:42 and leaves the setup-check entry blank. Work instruction `DEMO-SOP-041@6` requires the check to be recorded before release.

```mermaid
flowchart TD
    P["Synthetic evidence packet"] --> D["Draft observation"]
    D --> V{"Demo batch and references match?"}
    V -->|No| B["Blocked"]
    V -->|Yes| R["Awaiting auditor review"]
    R --> H{"Auditor evaluates the evidence"}
    H -->|Evidence insufficient| E["Request more evidence"]
    H -->|Evidence sufficient| F["Record a finding in the audit process"]
```

The example software stops at `AWAITING_REVIEW`. The two auditor outcomes describe the quality workflow.

## Why a quality manager would use it

The main opportunity is to reduce preparation and review rework when quality engineers repeatedly work from similar records. The checks also make document-reference errors visible before an engineer reads the draft.

| Task | Manual engineering workflow | With the demo workflow | Potential benefit |
|---|---|---|---|
| Prepare an audit observation | Find the batch record, locate the applicable instruction and write the first draft. | Generate a first draft from the supplied records with explicit source IDs. | Less time assembling and transcribing evidence once the packet is ready. |
| Check batch and document references | Compare the cited batch and revision during peer review. | Check batch and revision against the supplied packet before sending the draft to review. | Earlier detection of wrong references and fewer avoidable review loops. |
| Hand a case to another engineer | Explain which records informed the observation and where evidence is missing. | Give the reviewer a consistent draft format with source IDs. The reviewer records any evidence still needed. | Easier handovers and a clearer basis for resolving questions. |

The engineer still prepares the evidence packet, confirms whether the evidence supports the wording, and owns the audit decision. Include that work in any comparison. To test the business case, compare total engineer minutes per accepted observation, the number of drafts returned for reference corrections, and the number of unsupported claims found in review. The demo has no measured savings. For a one-off case, assembling the packet and reviewing the draft may take as long as writing it manually.

## Other production-quality use cases

These are candidate applications of the same approach. The included demo implements the process-audit example.

| Use case | AI and rule-based checks could prepare | Engineer decision |
|---|---|---|
| Incoming inspection | Link a receipt and inspection record to the matching lot and drawing revision, and flag missing results. | Decide disposition using the inspection evidence. |
| Control plan revision review | Flag mismatched characteristic IDs or revisions in a control plan and linked work instructions. | Assess whether the proposed control covers the process risk and approve changes. |
| Customer complaint and 8D | Assemble a draft problem description and timeline from complaint records, test results and containment actions. | Confirm scope, root cause and action effectiveness. |
| Corrective-action follow-up | Summarize action status and link the follow-up inspection records. | Decide whether the evidence supports closure. |

## Run offline

Use Python 3.10 or later from the repository root. The saved examples use the standard library and local JSON.

| Command | Expected result |
|---|---|
| `python audit_demo.py examples/draft-old-revision.json` | `BLOCKED`. The fictional batch requires revision 6. |
| `python audit_demo.py examples/draft.json` | `AWAITING_REVIEW`. The toy references match the packet. |
| `python -m unittest discover -s tests -v` | Five tests pass, covering eight invalid drafts and all three adapters with simulated responses. |

## Generate a draft with Claude, Codex, or Gemini

Install and authenticate your preferred CLI. Each command sends the same [drafting skill](skills/audit-evidence-drafting/SKILL.md) and [fictional packet](examples/packet.json) to that provider.

```sh
python draft_with_ai.py claude --out claude-draft.json
python draft_with_ai.py codex --out codex-draft.json
python draft_with_ai.py gemini --out gemini-draft.json
```

A successful run saves a new JSON file and reports `AWAITING_REVIEW`. A blocked draft leaves the output path empty. Exit codes are 0 for awaiting review, 1 for a blocked draft, and 2 for a CLI or input error. The auditor assesses whether the cited evidence supports the wording.

CLI references: [Claude Code](https://code.claude.com/docs/en/cli-reference), [Codex](https://developers.openai.com/codex/cli/reference), [Gemini CLI](https://geminicli.com/docs/cli/headless/).

## Trace System Development commercial licensing

This repository contains a standalone demonstration, a drafting skill and sample checks against fictional records. Trace System Development’s proprietary product guardrails and validation checks for reducing unsupported AI-generated claims will be available for purchase under a commercial license once TraceExcellence is complete.
TraceSystemDev.de
