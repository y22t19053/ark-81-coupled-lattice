# How to check the first round · 首期核查

[Opening snapshot](https://github.com/y22t19053/ark-81-coupled-lattice/tree/9eaec07d72ea19cdb5c4fd913c0be7ce67169306/2027) · [Issue 1](https://github.com/y22t19053/ark-81-coupled-lattice/issues/1) · [Protocol](PROTOCOL.md) · [中文复核单](REVIEW.zh.md)

## 2026-12-30 · Display and verification update

The [Chinese edition](https://y22t19053.github.io/ark-81-coupled-lattice/2027/cn/) has its own IDs, CN27-01 through CN27-18. Its year-end claims are independent of the MR27 probability exercise. Questions, the opening AI estimates, the public call and the MR27 protocol remain as published. The [pilot report](PILOT.md) re-renders the same exercise at the original preparation time, now labelled unlocked. [Original rendering](https://github.com/y22t19053/ark-81-coupled-lattice/blob/9eaec07d72ea19cdb5c4fd913c0be7ce67169306/2027/PILOT.md).

Classic share cards now count matching solutions among the six Classic hits. Expert uses its 705 hits. A pattern can appear in both. For example, G01 appears 3 times among 6 and 330 times among 705. The original simulation, inputs, masks and counts are unchanged.

中文专刊使用独立编号。原先发布的题目、概率和规则留在原版。网页练习记录按当前代号显示和导出，同一浏览器的使用者也能切换代号。初阶和进阶分享卡分别计算同一图案在各自过关组合中出现的次数。

## Verify the cutoff

| Record | UTC |
| --- | --- |
| Issue 1 opened | 2026-12-29 13:19:51 |
| GitHub opening commit, later of the two records | 2026-12-29 13:24:09 |
| First in-thread link to that snapshot | 2026-12-29 13:25:46 |
| Exclude from opening score at and after | 2026-12-31 10:00:00 |
| Earliest formal proposal | 2027-04-01 00:00:00 |

The issue opened before the full snapshot. Check the server-side publication event in addition to the commit time, particularly for any entry in the gap before the in-thread link. A timestamp in a file cannot establish public availability. Apply section 1 of the protocol. Only MR27-21 and MR27-24 enter this round. One eligible unedited comment can contain both forecasts. New comments replace only the questions named. Retain history and report any exclusions. Late observations never replace a timely opening forecast.

北京时间 2026 年 12 月 31 日 18 时整起，新增记录不进入开局分数。2027 年 4 月 1 日 8 时起，按 ISRO 和 ESA 对实际入轨时间的确认查证。发射和被水星捕获都不能代替目标入轨。主审与复审须独立，提案满七天才能确认。提案后十四天内含截止时刻均可申诉。有人提出有效异议就暂停该题得分。背景新闻、缺少消息、无人复核均不能自动结算。

## Prepare a private audit directory

1. Use the exact objects for 21 and 24 from the [published questions](https://github.com/y22t19053/ark-81-coupled-lattice/blob/9eaec07d72ea19cdb5c4fd913c0be7ce67169306/2027/data/questions.json) in a two-element array named `questions.json`. The scorer checks their canonical digest. Keep the two JSONL logs separate from the practice files. Empty logs are valid when there are no entries or rulings.
2. Read all pages of issue comments. Compare the original public version, author, edit history and independently preserved copy. Confirm that the author actually gave permission, the probability refers to the right question, and the reason is substantive. Exclude quotations of other entries, ambiguous or withdrawn consent and unverifiable edits. Never infer permission from a keyword alone. Register eligible rows in `forecasts.jsonl` with the GitHub login, service time, exact reason excerpt, `kind` set to `human`, `reuse` set to `evaluation-only`, and the full issue-comment URL as `receipt`. Use one consistent spelling of each login. Check account renames, duplicate identities and any conflicts manually.
3. Put the archived fields of admitted GitHub comments into the `comments` array in `receipts.json`. Preserve `id`, `html_url`, `created_at`, `updated_at`, `body` and the author's `user.id`, `user.login`, `user.type`. Keep a separate manifest of reviewed versions, timestamps and exclusions. Keep the raw archive private. Publish only information covered by the public evaluation consent.
4. The `reviews` object in that file has one key per log row ID. Each value records `verified` as true only after human inspection, plus `url`, `at` and `event`. For forecasts include the exact `value` string such as `70%` and the explicit `consent` phrase. For a probability spelled out in words, preserve the quote and also record its human-verified `transcribed_p`. For formal actions in `decisions.jsonl`, include `reviewer`, `action`, `outcome` if applicable, and `evidence`. Both logs require `time_basis` set to `public-receipt`. Review the actual evidence and receipt for every action. Follow the [decision procedure](PROTOCOL.md#4-independent-adjudication).
5. Compare the two outputs below against the archived originals. Inspect all fields flagged for review. A successful run checks internal consistency only. It cannot prove identity, consent in context, snapshot authenticity or complete coverage. Report unresolved and void counts even if zero people submitted. The AI draft stays outside this competition.

```sh
python3 score.py --data PATH --receipts
python3 audit_report.py --data PATH --receipts
```

Use [synthetic fixtures](tests/test_public.py) for format examples. They stay in memory. An empty archive uses `{"comments":[],"reviews":{}}`. With a historical snapshot add `--as-of` and the matching UTC timestamp. Do not include later rows in that snapshot.
