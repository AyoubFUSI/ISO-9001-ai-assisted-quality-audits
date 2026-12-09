# Evidence Before Approval

[Deutsch](WHITEPAPER.de.md) · [Project overview](README.md)

**AI-assisted process auditing with production records and human review**  
Mohamed Ayoub Aichouni

## 1. A batch traveler with a blank entry

The fictional work instruction `DEMO-SOP-041@6` requires the operator to record a setup check before releasing the first part. The traveler `DEMO-TRAVELER-201@1` records release at 08:42 and leaves the check entry blank. The two records support the following draft observation.

> The supplied traveler for batch DEMO-BATCH-201 records first-part release at 08:42 and has a blank setup-check entry. DEMO-SOP-041 revision 6 requires recording the setup check before first-part release.

An auditor can ask whether another record contains the result, or record a finding limited to the facts shown. A blank entry leaves open whether the operator performed the check. The same source IDs could accompany a draft that says “The setup check was skipped.” That wording would pass the demonstration’s reference checks and require correction during review.

## 2. From inspection requirement to audit observation

A production inspection plan can identify the check, when to perform it and where to record the result. In this example the work instruction supplies the criterion, and the batch traveler is the record under review. If the traveler leaves the result blank, the auditor can ask where the check is normally recorded and compare a second record if one exists. That follow-up determines whether the available evidence supports a finding about documentation or warrants investigating the process itself.

### Check references before review

The sample tool compares the draft’s batch ID and source IDs with the values supplied in the fictional packet. If the draft cites revision 5, the tool blocks it because the packet requires revision 6. If the IDs match, the workflow stops at `AWAITING_REVIEW`.

```mermaid
flowchart TD
    C["Work instruction rev. 6"] --> D["Draft with two source IDs"]
    T["Batch traveler rev. 1"] --> D
    D --> A["Auditor reads cited records"]
    A --> Q{"Evidence supports the wording?"}
    Q -->|Yes| F["Record the observation"]
    Q -->|Unclear| E["Request more evidence"]
```

## 3. Verification and limits

The public test criterion is **zero drafts sent to review for eight invalid variants**. The variants cover an old revision, an invented reference, a different batch’s record, a missing required record, a mismatched batch ID, a decision embedded in the draft, a malformed reference, and duplicate references. A valid example reaches `AWAITING_REVIEW`.

The examples replay authored drafts. The optional CLI runner can generate a draft with Claude Code, Codex or Gemini CLI using the same sample skill and packet. The automated tests simulate provider responses. The examples establish behavior for the supplied cases. Model accuracy, time savings and performance in live audits remain unmeasured.

## 4. TraceExcellence commercial licensing

This is a standalone public example using fictional data and illustrative checks. TraceExcellence’s proprietary product guardrails and validation checks for reducing unsupported AI-generated claims will be available for purchase under a commercial license once TraceExcellence is complete.
