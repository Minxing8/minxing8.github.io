---
title: Decision-Calibrated World Models
description: Does a world model's uncertainty tell you when its errors will change a decision? A measured decision-regret benchmark for model-based planning.
img: assets/img/projects/decision-calibrated-world-models/chosen_candidate_true_rank.png
importance: 3
category: experiments
venue: Research notes · 2026
tags: [world models, uncertainty, planning]
permalink: /projects/decision-calibrated-world-models/
---

<p class="lead">Does a world model's uncertainty tell you when its errors will change a decision?</p>

<blockquote class="block-tip"><p><strong>Note.</strong> This is an internal research project; the code and data are not public. This page shares the questions, findings (including negative ones) and directions.</p></blockquote>

## Motivation

A world model used for planning is wrong all the time, and most of that error does no harm. If every candidate action is mispredicted by about the same amount, the ranking holds and the planner still picks the right action. The harmful error is the rarer kind that swaps two candidates. So a model can score well on prediction error and still be a poor planner, and the reverse can also happen.

Most work on calibrated uncertainty for world models calibrates against _prediction_: "how far off is the imagined next state or return?" This project asks the same question about _decisions_. The target is **decision regret**, the return given up by acting on the model's ranking instead of the true one:

$$G = \max_k R(a_k) - R\big(a_{\arg\max_k \hat{R}(a_k)}\big)$$

The goal is to calibrate P(G > δ | uncertainty), not P(prediction error > δ | uncertainty). The project keeps three quantities apart throughout: prediction error, ranking error and decision regret. Every correlation reported names which of the three it was measured against.

## Approach

- **Measured ground truth, not a proxy.** Simulators can be rewound. For each real environment state, the physics is snapshotted and a frozen Dreamer-style latent world model imagines the return of 32 candidate action sequences (horizon 15). The _same_ sequences are then executed in the real simulator from the _same_ restored state. Regret is therefore measured, not estimated.
- **Determinism is checked on every state.** For each state, one candidate is replayed twice, and its rewards, physics states and rendered frames must match bit for bit. On Meta-World this caught a subtle bug: the mocap body and the solver's warm start sit outside the usual physics-state vector and must be restored too.
- **One frozen model.** A single competent checkpoint per task is trained and never updated. Any change in uncertainty therefore can't come from a change in the policy.
- **An audit, then a method, then a closed loop**, each with a pass/fail gate written down before any results existed:
  1. Do the model's built-in uncertainty signals predict decision regret as well as they predict prediction error? The signals were posterior entropy, sampling variance, latent-rollout variance, reward and value spread, ensemble disagreement and distance to the training data.
  2. Can a small risk head that reads only those signals reach AUROC ≈ 0.75 against a decision-failure label?
  3. Does subtracting a calibrated risk bound during planning reduce failures under distribution shift?
- **Splits and confidence intervals use whole trajectories**, because states from one rollout share history. Results are reported separately for each shift family (visual, dynamics, action noise, occlusion) rather than pooled.

## Key findings

**The gap between prediction and decision is real.** The ensemble's disagreement about dynamics tracks prediction error at a rank correlation of about 0.65, yet says almost nothing about which candidate the planner should pick. Across the audited signals, correlation with prediction error exceeds correlation with decision regret by about +0.31 on average, and by +0.47 for the worst signal.

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/decision-calibrated-world-models/signal_misalignment_scatter.png" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Each point is one uncertainty signal of the frozen world model. Almost all fall below the diagonal: they track prediction error more closely than decision regret. (Simple per-state averaging; states with a real decision only.)</div>

**Ordering the candidates well is not the same as picking the winner.** On DMC Walker-walk, the frozen model's ranking of the 32 candidates has a rank correlation of 0.61 with the true ranking, yet its top choice is the true best only 5.7% of the time. Prediction-based scores cannot see this gap. On states that involve a real decision, the model's pick has a median true rank of 8 out of 32 on Walker and 3 out of 32 on Meta-World Push. The model clearly beats random choice: mean regret is 3.4 vs. 7.4 on Walker and 19.6 vs. 46.5 on Push. It is still far from the oracle, which has zero regret by definition.

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/decision-calibrated-world-models/chosen_candidate_true_rank.png" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Where the model's chosen candidate really ranks among 32 (states with a real decision only). The ordering is reasonable (rank correlation ≈ 0.65–0.70), yet on Walker the top pick is the true best only 6.4% of the time.</div>

**The method gate was not met.** Decision-risk heads fitted on the model's own signals reached AUROC 0.596, 0.635 and 0.690. All three are above chance and one beats every single signal on its task, but none reaches the pre-registered 0.75. The closed-loop planning test tells the same story in terms of return. A planner given the _true_ regret gains +44.2 return over the plain planner. The fitted head gains +11.3, and a standard sampling-variance penalty does better at +22.6.

<div class="row mt-3">
  <div class="col-sm">
    {% include figure.liquid loading="lazy" path="assets/img/projects/decision-calibrated-world-models/method_gate_riskhead_and_planning.png" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">Left: fitted decision-risk heads fall short of the pre-registered 0.75 AUROC gate. Right: closed-loop planning gains over the plain planner.</div>

**A reusable benchmark.** The released sets contain 1,000 Walker states (831 with a real decision) and 384 Meta-World Push states (235 with a real decision). Each state has 32 candidates with measured true returns, the frozen model's predictions and nine internal uncertainty signals. Any method that can assign a value to an action sequence can be scored on them. Three scoring controls with known answers come with the sets: an oracle ranker must get zero regret, a random ranker must match the analytic bound, and an oracle risk score must reach AUROC 1.0. The third control caught an argument-order bug that had silently returned `nan` for every real signal.

## What we learned

- **Prediction confidence and decision reliability are different things.** The project measured this directly rather than arguing for it. Calibrating a world model's uncertainty against prediction error is the wrong target if the model is used to plan.
- **The negative result is stated narrowly on purpose.** The internal signals we evaluated do not carry decision-reliability information that is strong and consistent enough to support the proposed risk predictor. They are not empty: every head beats chance. Conformal or other post-hoc calibration cannot fix this either, because calibration rescales a score and cannot create an ordering that isn't there.
- **"Trivial" states matter.** In about a sixth of Walker states and a third of Meta-World states, every candidate earns the same true return. Averaging over these inflates every accuracy figure. They are reported separately and excluded from scoring by default.

## Future directions

- **Make decision quality a training target.** Training a world model on action ranking or regret sensitivity from the start, rather than probing a frozen model afterwards, is the version of this question most worth reopening.
- **Use the benchmark as an evaluation tool.** Score other world models and planners on decision regret alongside prediction error, using the same measured true returns.
- **Extend the coverage.** Add more tasks and per-shift analyses. The restore procedure has already been verified on a second Meta-World task.

## Status

Stage 1 is complete (2026). The phenomenon gate was met, the method gate was not, and the risk-head line is closed. The decision-regret benchmark and its scoring controls are kept as the lasting output. The code is not yet public.
