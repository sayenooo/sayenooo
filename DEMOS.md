# Technical demo collection

[Profile](README.md) · [Project evidence](PROJECTS.md) · [Portfolio showcase](https://sayenooo.github.io/showcase/)

HealthCar's current public repository is an overview; historical evidence links may no longer be publicly accessible. This gallery distinguishes a usable application, recorded presentation media, retained scientific figures and plots derived from measured receipts. It does not present mockups as working software. Links to original research assets use fixed commits when available. No new raw data or videos are copied.

## Interactive demonstrations

| Project | Entry point | Scope |
| --- | --- | --- |
| HealthCar | [Cockpit V3 — current public demo](https://healthcar-iot-cockpit.onrender.com/v3/) | Simulated telemetry; independent physical-EV validation remains open. |
| Document Assistant | [Browser demo](https://sayenooo.github.io/labs/document-assistant/) | Lexical BM25 retrieval and evidence prompts; local LLM generation is separate. |
| Recommendation System | [Local launch instructions](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/recommendation-system) | Offline MovieLens ranking and local UI; not a hosted API. |
| MLOps | [Local API and Docker setup](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/mlops) | Verified model lifecycle and container acceptance. |
| Computer Vision | [Local inference instructions](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/computer-vision-demo) | Verified desktop/mobile inference with Fashion-MNIST weights. |

| ML Inference API | [Public health](https://sayenooo-ml-inference-7i58.onrender.com/health) · [Deployment evidence](https://github.com/sayenooo/sayenooo.github.io/blob/main/labs/model-serving/RENDER_DEPLOYMENT.md) | Verified Render deployment and six public HTTPS checks; predictions require authorization. |

Live endpoints are links, not a new availability check.

## Browser acceptance and recorded UI evidence

| Project | Evidence | What it establishes |
| --- | --- | --- |
| HealthCar | [Public research workspace](https://healthcar-iot-cockpit.onrender.com/v3/) · [Public case study](https://sayenooo.github.io/projects/ev-predictive-maintenance/) · [Browser artifact](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system/actions/runs/48821017235/artifacts/16543135978) | 13/13 public HTTP routes passed in the recorded recheck; the browser artifact is from separate local CI acceptance. |
| HealthCar IoT | [Cockpit screenshot artifact](https://github.com/sayenooo/HealthCar-IOT/actions/runs/47787769006/artifacts/16045651457) · [Browser acceptance run](https://github.com/sayenooo/HealthCar-IOT/actions/runs/47787769006) · [Historical MQTT evidence](https://github.com/sayenooo/HealthCar-IOT/blob/main/iot/DEFENSE_ACCEPTANCE_2026-12-07.md) | Five cockpit screenshots reported by the project README; synthetic cockpit and research library, not run-specific historical replay. The separate manual historical run has student-reported evidence for eight checks. |
| Recommendation System | [Browser acceptance run](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48816357599) | Recorded local browser acceptance; no retained screenshot artifact listed. |
| ActivityMap | [Current demo walkthrough](https://github.com/sayenooo/ActivityMap/blob/feat/night-category-ux/docs/DEFENSE_DEMO_V341.md) · [Screenshot inventory](https://github.com/sayenooo/ActivityMap/tree/feat/night-category-ux/docs/screenshots/v341) | Candidate walkthrough only; image files are not confirmed committed. |

Artifact metadata checked on December 12, 2026: both linked HealthCar browser archives were listed and not expired. Contents have not been independently opened in this review. GitHub sign-in and retention may affect downloads. These are existing run artifacts, not new live captures.

## HealthCar — retained laboratory forecast comparison

![NASA laboratory SOH forecast MAE, selected procedure and baselines](https://raw.githubusercontent.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system/581a0749176480893dbf9e859603ce9bc35b8cb3/docs/figures/bdapp_nasa_mae.svg)

[Original figure](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system/blob/581a0749176480893dbf9e859603ce9bc35b8cb3/docs/figures/bdapp_nasa_mae.svg) · [Research report](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system/blob/581a0749176480893dbf9e859603ce9bc35b8cb3/docs/BDAPP_FINAL_RESEARCH_REPORT_20261201.md)

Four held-out laboratory cells. Lower MAE is better. The selected procedure beats persistence at all three shown horizons but not mean drift at +5 and +10 cycles. This is not an independent physical vehicle fault-validation result.

## HealthCar IoT — presentation preview

[![Retained cinematic keyframes](https://raw.githubusercontent.com/sayenooo/HealthCar-IOT/057b30c1f12b8121f7e71b20c64f8c470ce97ae2/semester/defense/cinematic/HealthCar-Cinematic-Keyframes.jpg)](https://github.com/sayenooo/HealthCar-IOT/blob/057b30c1f12b8121f7e71b20c64f8c470ce97ae2/semester/defense/cinematic/HealthCar-Cinematic-Preview.mp4)

[Watch original preview](https://github.com/sayenooo/HealthCar-IOT/blob/057b30c1f12b8121f7e71b20c64f8c470ce97ae2/semester/defense/cinematic/HealthCar-Cinematic-Preview.mp4) · [Render instructions](https://github.com/sayenooo/HealthCar-IOT/blob/057b30c1f12b8121f7e71b20c64f8c470ce97ae2/semester/defense/cinematic/README.md) · [Local cockpit setup](https://github.com/sayenooo/HealthCar-IOT)

Published Blender presentation preview: 576 × 324, 10 FPS. It is a cinematic illustration, not a recording of physical EV telemetry or a confirmed final HD render.

## Flight Trajectory Analysis — retained cluster visualization

![Cluster overview for the retained LHR–FRA analysis](https://raw.githubusercontent.com/sayenooo/flight-trajectory-analysis/e3fe3b214703911bae09de4589f175b732bb2429/data/lhr_fra_hdbscan_mcs10_ms5/clusters_overview.png)

[Original figure](https://github.com/sayenooo/flight-trajectory-analysis/blob/e3fe3b214703911bae09de4589f175b732bb2429/data/lhr_fra_hdbscan_mcs10_ms5/clusters_overview.png) · [Results and method](https://github.com/sayenooo/flight-trajectory-analysis/blob/e3fe3b214703911bae09de4589f175b732bb2429/docs/RESULTS.md) · [Geometry and provenance CI](https://github.com/sayenooo/flight-trajectory-analysis/actions/runs/48834584378)

309 accepted flights; exploratory HDBSCAN grouping, four clusters and 14 noise flights. Geometric outliers are not established safety or operational events.

## Computer Vision — measured robustness

![Comparison of linear and CNN accuracy under fixed synthetic corruptions](assets/vision-robustness.svg)

Chart derived directly from the [retained robustness receipt](https://github.com/sayenooo/sayenooo.github.io/blob/main/labs/computer-vision-demo/reports/fashion-robustness-20261211.json). No new model training. The three-pixel shift reduces CNN accuracy from 88.64% to 45.85%; the CNN is also slightly worse than linear under the selected Gaussian noise condition.

## Additional engineering evidence

- [GMM reproduction run](https://github.com/sayenooo/gmm-with-em-project/actions/runs/48834522386): 48 converged starts; four tests; AIC selects K=5 and BIC K=3. Generated plot files are local outputs, not committed screenshots.
- [ActivityMap demo walkthrough](https://github.com/sayenooo/ActivityMap/blob/feat/night-category-ux/docs/DEFENSE_DEMO_V341.md): team candidate, prior device launch and regression evidence; full post-update acceptance remains pending. No verified current UI screenshot included.
- [Chess local setup](https://github.com/sayenooo/chess/blob/main/QUICK_START.md) and [configuration CI](https://github.com/sayenooo/chess/actions/runs/48827970819): not full gameplay or production acceptance; no verified UI capture included.

All project-level outcomes retain the academic and team contribution context, including the use of AI tools.
