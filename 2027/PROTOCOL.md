# Season 2027 · Verification protocol v0.1

**First public round.** [Submit in issue 1](https://github.com/y22t19053/ark-81-coupled-lattice/issues/1). Questions MR27-21 and MR27-24 opened on 29 December 2026 at 13:19:51 UTC. The other 22 questions are a practice set. Use one unedited comment per revision, include the question ID, probability, a reason and the explicit phrase “Score my forecast” or “同意公开计分” for public evaluation. A new comment replaces only the questions it mentions. Show the GitHub alias. Archive each original link and content separately for validation. The uncalibrated AI reference in the launch post is outside the human competition. The page runs locally in your browser. Saving a private entry never posts it.

 The first trial asks whether two independent readers can decide the same question from the same evidence. Publish their disagreement even if it embarrasses the editor.

## 1. Declare the question before collecting votes

Each row of [questions.json](data/questions.json) fixes a binary proposition, ID, version, bilingual criteria, deciding authority, observation period, proposed cutoff and review dates. The background URL is context for forecasting. A closing ruling needs actual outcome evidence. For 01–18 the Chinese text controls, for 19–24 the English text controls. Flag any material discrepancy before accepting entries. Once open, keep the original text with its entries. Corrections that change the outcome need a new ID and a future cutoff.

Use the issuer’s or venue’s local dates unless the item specifies otherwise. Cross-border space deadlines use UTC. Treat 31 March as inclusive through 23:59:59 UTC. Q1 means the event in January through March 2027, as distinguished from the date of a later confirming statement. Check that an event has not already occurred before opening. If a required definition changes or evidence is inaccessible, leave pending through the evidence window, then propose void. When confirmed records show a required event did not occur within the window, rule no. Apply cancellation and other explicit item exceptions first.

| Stage | UTC | Beijing |
|---|---|---|
| Practice records start | 2026-12-29 00:00 | Dec 29, 08:00 |
| Opening-score lock, exclusive | 2026-12-31 10:00 | Dec 31, 18:00 |
| Start checking 21 and 24 | 2027-04-01 00:00 | Apr 1, 08:00 |
| Start checking other items | 2028-01-01 12:00 | Jan 1, 20:00 |
| Evidence proposal deadline | 2028-06-30 23:59:59 | Jul 1, 07:59:59 |

Actual public collection can start only after the rules and a question snapshot are publicly recorded. A record requires its own independent receipt after that time. For this round use the later of the question snapshot time and the server-side opening time in issue 1. The two public questions are specified directly in the opening post. Never count a late entry toward the opening score. A later contest needs a new season ID, prospective questions and a new freeze. Never promote old draft timestamps into public entry times. The browser clock is for practice.

## 2. Submit one claim or the whole set

Use one UTF-8 JSON object per line. Avoid personal information. Every ID is unique across forecast and decision rows, consisting of ASCII letters, digits, underscores and hyphens, up to 80 characters. Times include seconds and end with Z. All examples below are illustrative.

```json
{"id":"demo-rin-21","event":"MR27-21","version":1,"actor":"Rin","kind":"human","at":"2026-12-30T03:00:00Z","p":0.6,"reason":"I would lower this after a missed integration milestone.","previous":null,"reuse":"evaluation-only","time_basis":"local-unverified"}
```

- Write probability of YES as a decimal in [0,1]. Use one stable pseudonym per participant. Put the latest forecast ID for the same actor and event in previous when updating. Dates strictly increase. Append corrections to the end of the appropriate log. Keep the initial row.
- In a **separate reviewed snapshot**, the editor maps an explicitly consented submission to its service-recorded receipt time. Preserve the submitted device time separately as client_at. Include time_basis set to public-receipt and receipt set to an HTTPS permalink for the exact content and version. If one submission file contains many edits, its receipt proves only what was public at that point. Archive prior versions independently. One update per actor and event per time point. The editor checks version, rights, authorship and timeliness. If an edit is untraceable, exclude the affected entry and list the reason.
- A repository commit’s author date alone is insufficient. Prefer a third-party event time attached to a public version, plus an independent archive of its content. Record the rules release, submissions and end-of-lock export separately. An editable comment alone does not prove its original wording. A file in Git alone is not immutable.
- Reuse defaults to evaluation-only. Collect separate, informed permission for public display and any training use. Require proof of permission and distribution rights outside this flag. Training-opt-in is a recorded choice, never a sufficient license on its own. No raw emails, unpublished personal data, private model traces or unlicensed source text.
- AI rows also need model, run, access and information_cutoff. For a competitive run archive the actual model version, prompt, accessible evidence with timestamps, retrieval policy, seed when supported, and sampling count. Exclude leaked outcomes. This pilot AI draft lacks a controlled run record and stays a demonstration. Disclose that the numbers are visible in source. The blind reveal is a user-interface feature. Run a fresh held-out set or keep comparison entries unpublished until lock for a stricter evaluation.
- Market rows require source and terms_match=true. Human review compares time zone, event, venue, threshold, data source, cancellations, fees, activity and settlement wording. Attach provider, observation time, contract URL and quote convention. If incomparable, omit and list the mismatch. Report markets separately. No live feeds, deposits, user balances or trading functions are provided.

## 3. Separate learning from scoring

The last record strictly before freeze per actor and event is the frozen estimate. Later records before review_from are commentary and available for review, even if the answer has become known. Exclude these from accuracy, model training examples of prospective judgment and rankings. For future dynamic scoring pre-register an independent information cutoff for each event and fixed forecast horizons.

A likelihood ratio is P(evidence given YES) divided by P(evidence given NO). With prior 0.4 and LR 2, the revised probability is 0.4 × 2 / (0.6 + 0.4 × 2) = 4/7. The browser calculator previews it. For a machine-checked update store a decimal probability with sufficient precision and the optional lr field on a linked new row. The scorer checks the result to 0.00001. Manual revisions need no LR. Record where the LR came from and check whether several sources repeat the same signal. A plausible-looking LR does not validate an estimate.

## 4. Independent adjudication

Anyone may submit evidence or request correction. A non-participating reviewer must log a formal action. First reviewer names the decisive fact, cites a primary source and archives any additional required sources. Use an evidence page with preserved accessible links when multiple attestations are required. A different reviewer verifies the same outcome after at least seven full days. Forecasters may not review the same question. Editors, sponsors and consultants with an interest recuse themselves. Reviewers disclose affiliations. Pseudonym checks are automated, identity and affiliation checks are manual.

```json
{"id":"demo-d1","event":"MR27-21","version":1,"action":"propose","outcome":"yes","at":"2027-04-02T08:00:00Z","previous":null,"reviewer":"R1","evidence":"https://example.org/evidence","reason":"Illustrative fixture only."}
```

Chain each decision through previous for its event. Every action requires timestamp, reviewer, reason and evidence. Apply the same public receipt policy as for forecasts. Use propose then confirm with matching outcome yes, no or void. Within 14 days of the proposal, including after confirmation, a dispute suspends that result and removes it from scoring. A fresh proposal restarts both windows. While appeal_open is true, mark published results provisional. A fresh proposal after the deadline can only propose void. Have an independent reviewer address appeals promptly. Missing evidence never auto-settles. If no one is available the status stays pending or disputed. After the appeal period, publish any exceptional correction in a new explicitly versioned report with the old one linked.

## 5. Publish the full denominator

- **18 original headlines** use yes, no, pending and void totals. The denominator remains 18. The new world set is separate. Do not reinterpret an AI estimate below 50% as changing an original headline.
- **24 probability questions** use mean squared error, Brier = mean((p − y)²), y is 1 for YES or 0 for NO. Lower is better. A constant 50% gives 0.25 on any settled binary set. Never assign a score to void or unresolved events. Report all exclusions, answer coverage and IDs. A useful next baseline is a documented topic base rate available at opening.
- **Calibration** reports mean forecast, observed frequency and count for each populated bucket [0,.2), [.2,.4), [.4,.6), [.6,.8), [.8,1]. A single Brier score combines more than calibration. Small, selected, correlated samples cannot support an expertise claim. See [probability calibration](https://scikit-learn.org/stable/modules/calibration.html).
- **Crowd** uses the median of one timely probability per verified human alias per event, starting at three. Three is a display rule. Report sample size and recruitment channel. Avoid claims of representativeness. Exclude AI and market data from this median. Same-question comparisons restrict to the intersection of timely, decided items for participating human and AI entries with at least one frozen forecast. Compare crowd or market against someone only on their explicit shared IDs. No overlap means no comparison.
- **Dependence** is flagged by cluster. Report related pairs such as 02 and 20, 05 and 06, 07 and 08, and 17 and 18 together. Consider sensitivity by dropping each linked group in turn. Repeated updates do not increase the number of observations.
- **ARK-81** is a deterministic scenario study. Keep masks, inputs and mechanics separate from probability forecasting. A small number of reversing cells is a prompt to inspect assumptions.

## 6. Reproduce the audit

Use a clean dated snapshot with a manifest of the received versions. Use score.py --data PATH --receipts for the JSON report and audit_report.py --data PATH --receipts for Markdown. With --as-of the program rejects rows from the future. Supply the matching historical snapshot. Keep raw input and independent review notes alongside the report. A second group should be able to reproduce the results from those files alone. No automatic network verification, identity proof, live collection or deadline scheduler runs here.
