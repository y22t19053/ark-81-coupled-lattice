# 明日之后 · After Tomorrow 2027

**[One million authorized. How many in 2027? · 明日之后跨年特刊](https://y22t19053.github.io/ark-81-coupled-lattice/2027/orbit/)**　[简中](https://y22t19053.github.io/ark-81-coupled-lattice/2027/orbit/?lang=zh) · [Watch](orbit/starmind.mp4) · [Reproduce](orbit/)

I expect SpaceX to deploy **1–99 Starmind AI satellites** in 2027. My model started with the power equivalent of 16,343 by year-end. Change the first year and watch three of the same 81 scenarios flip. ORB-01 is scored separately.

[Earlier special · Three races / 三场竞速](https://y22t19053.github.io/ark-81-coupled-lattice/2027/race/) · [Original rules](race/)

**[Watch 2027 in 60 seconds · 一分钟未来新闻](https://y22t19053.github.io/ark-81-coupled-lattice/2027/bulletin/)**　[MP4](bulletin/2027.mp4) · [Transcript / 字幕](bulletin/transcript.md)

Five forecasts from the CN27 edition, told as a simulated news bulletin. Recorded in December 2026 with original animation, synthetic English narration and bilingual captions. [Read the rules for the robot race](https://y22t19053.github.io/ark-81-coupled-lattice/2027/en/#n07).

[**18 calls for 2027 · English edition**](https://y22t19053.github.io/ark-81-coupled-lattice/2027/en/) · [One-page forecast sheet](en/calls.png) · [Coffee](en/coffee.png) · [Robot half marathon](en/race.png) · [Two spacecraft](en/orbits.png) · [Spot the difference](en/spot.png)

[**中文专刊 · 2027 年终总结，我先写完了。**](https://y22t19053.github.io/ark-81-coupled-lattice/2027/cn/)　·　[保存一图流](cn/2027.png)　·　[18 条来源与判定](cn/calls.json)　·　[复算](cn/check.py)

中文专刊使用独立编号 CN27，和原有 MR27 题库分开核对。[首发记录与本次更新](AUDIT.md)

**Can you get exactly 41?** Three sliders. 81 scenarios. Six solutions in Classic mode.

[**Play the challenge**](https://y22t19053.github.io/ark-81-coupled-lattice/2027/?lang=en#challenge)　·　[中文挑战](https://y22t19053.github.io/ark-81-coupled-lattice/2027/?lang=zh#challenge)　·　[**Make a forecast / 预测两件真事**](https://y22t19053.github.io/ark-81-coupled-lattice/2027/)　·　[**Public entry / 公开答题**](https://github.com/y22t19053/ark-81-coupled-lattice/issues/1)

[![Can you get 41 out of 81? A nine-by-nine grid with 41 filled circles](cover.png)](https://y22t19053.github.io/ark-81-coupled-lattice/2027/#challenge)

## One model, many answers

In this model, a win means SpaceX leads OpenAI, Anthropic and Google in annualized enterprise AI software revenue in Q4 2036. Each dot stands for a combination of assumptions. Four inputs with three levels each yield 81 scenarios. The three sliders control the spending ceiling, the tenants’ reaction to price and the effects of operating hardware in orbit.

At 0 / 0 / 0 the model gives SpaceX 80 wins. At 1 / 1 / 1 it gives zero. Try to get exactly 41. Try again with a different set of inputs. Did the same cells light up?

| All sliders from 0 to 1 | Settings | Deterministic trajectories | Exactly 41 wins | Distinct winning grids |
|---|---:|---:|---:|---:|
| Classic · step 0.10 | 1,331 | 107,811 | 6 | 4 |
| Expert · step 0.02 | 132,651 | 10,744,731 | 705 | 12 |

Classic is a subset of Expert. These counts describe the model’s sensitivity. There are no probability weights. **41 wins does not imply a 41/81 chance of success in the real world.** The results come from a deterministic simulation. See the [original model](../README.md) and [what would challenge it](MODEL-CHECKS.md).

<details>
<summary>Solutions and reproducible results · 展开看答案</summary>

[Classic results](challenge/coarse.json) · [Expert results](challenge/fine.json) · [All 705 qualifying settings](challenge/all-705.csv) · [12 grid masks](challenge/grids.json) · [Collection card](grids.png)

The most common qualifying pattern has 330 solutions in Expert mode. The rarest has just three. IDs sort by descending frequency and then by the lexicographic list of winning cells. Cell IDs run left to right, top to bottom, S01 to S81. The scan JSON includes the complete histogram and the winning masks for 41 only.

</details>

## Two real missions, one deadline

Make your own calls for the first quarter of 2027. Will [Gaganyaan G1 reach Earth orbit](https://y22t19053.github.io/ark-81-coupled-lattice/2027/?q=21&lang=en)? Will [BepiColombo’s MPO reach its science orbit around Mercury](https://y22t19053.github.io/ark-81-coupled-lattice/2027/?q=24&lang=en)? Give a probability and name one fact that would move it.

**Public entries go in [issue 1](https://github.com/y22t19053/ark-81-coupled-lattice/issues/1) before 31 December 2026 at 10:00 UTC.** The issue contains the public call, two uncalibrated AI reference probabilities and opt-in terms. Post a fresh comment for changes. Only unedited, verifiable comments with explicit scoring permission are eligible. All other questions are for practice. There is no financial stake.

Saving in the page keeps entries in your browser. The public GitHub thread is a separate action. An export includes the selected alias and its reasons. Anyone with access to this browser can switch aliases. A share card omits reasons. Avoid sensitive data. Responses to posts elsewhere stay outside the scoring pool.

## 明日之后 · 2027 第一期

先问两个问题。印度 G1 能不能在一季度进入地球轨道？欧日水星任务的 MPO 能不能在同一季度进入预定科学轨道？发射升空和被水星捕获都还差一步。两道题分别判，认实际到达时间，官方通报可以晚发。

[自己先猜](https://y22t19053.github.io/ark-81-coupled-lattice/2027/?lang=zh) · [提交公开答案](https://github.com/y22t19053/ark-81-coupled-lattice/issues/1) · [复核单](REVIEW.zh.md) · [原模型的三条证伪条件](MODEL-CHECKS.md)

公开轮只收 21、24 两题。北京时间 **2026 年 12 月 31 日 18 时前**，到首帖回复题号、概率、改口条件及「同意公开计分」。修改请另发一条。网页保存只存在本机。其余 22 题可自行练习。原版 18 个标题和 AI 主观概率分两份记录。AI 的判断不代表作者或读者，未经校准。2027 年 4 月 1 日起依据公开证据复核，争议可以在原帖提出。

## Reproduce / 复算

From this directory, use Python 3.10+ with the standard library. Optional Node.js 18+ runs the ARK parameter scan. Run only code you trust.

```sh
python3 -m unittest discover -s tests -v
python3 example.py
python3 score.py
python3 audit_report.py
python3 cn/check.py
node tests/test_page.cjs
node scan.cjs
node scan.cjs --fine
```

[24 bilingual questions](data/questions.json) · [AI practice records](data/forecasts.jsonl) · [Unscored opening snapshot](PILOT.md) · [Decision rules](PROTOCOL.md)

The included data directory is a simulation fixture containing one AI draft across 24 questions, with no human scores or outcomes. It is separate from the live GitHub replies. The data timestamps mark preparation, not publication. No model-training rights are requested from participants. The opening post is the record of the two public estimates. The public comparison uses shared resolved questions only. Keep the full list of voids and unresolved events.

Use a separate reviewed data directory for official entries. Supply the two opening question objects, the two reviewed logs and a private `receipts.json` archive. See [audit instructions](AUDIT.md) for `python3 score.py --receipts --data PATH`. Inspect evidence and timestamps manually. That command must reject the bundled practice data. The client embeds the issue-time practice set and can be refreshed with `python3 refresh.py`. The calculator does not fetch GitHub comments or resolve events by itself.

[Original ARK-81 engine by Jason Yao](https://github.com/y22t19053/ark-81-coupled-lattice/blob/e2dfddffc69655a4965a2352ebff86fa27c866d3/index.html) · [MIT notice for the reused engine](ARK-LICENSE.txt)
