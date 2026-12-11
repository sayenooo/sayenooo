# Engineering portfolio — evidence guide

Start with the [profile](README.md) or [online resume](https://sayenooo.github.io/resume/). All results below describe scoped project-level outcomes; none imply commercial experience or production readiness. AI-assisted development and team contributions are identified in project documentation.

[Technical demo collection and original visual evidence](DEMOS.md)

## Review in five minutes

1. [HealthCar live research prototype](https://healthcar-telemetry.onrender.com/) — interface and research workflow.
2. [Document Assistant browser demo](https://sayenooo.github.io/labs/document-assistant/) — browser-local BM25 retrieval, not hosted LLM generation.
3. [MLOps lifecycle evidence](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48818171433) — model version switching and rollback.
4. [Computer Vision benchmark](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48818852130) — train/validation/test protocol and comparison.

## Research and application projects

| Project | Reproduction / documentation | Scope and limits |
| --- | --- | --- |
| [HealthCar](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system) | [RC4 academic submission index](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system/blob/main/docs/BDAPP_RC4_SUBMISSION_INDEX_20261212.md) | Ten research tasks, independent physical-EV and full G5/G6 acceptance remain open; public web candidate is separate. |
| [HealthCar IoT](https://github.com/sayenooo/HealthCar-IOT) | [Course report](https://github.com/sayenooo/HealthCar-IOT/blob/main/semester/FINAL_REPORT.md) | Historical replay and synthetic cockpit separated; deterministic advisory policies, not LLM. |
| [ActivityMap](https://github.com/sayenooo/ActivityMap) | Repository README and team architecture | Mobile/backend team project; full post-update acceptance pending. |
| [Flight Trajectory Analysis](https://github.com/sayenooo/flight-trajectory-analysis) | Repository README and retained results | 309 accepted flights, 1,121,503 position observations; exploratory clustering. |
| [GMM with EM](https://github.com/sayenooo/gmm-with-em-project) | Repository README | NumPy EM, 48 reference initializations; not proof of global optimum. |
| [Chess](https://github.com/sayenooo/chess) | [Configuration CI](https://github.com/sayenooo/chess/actions/runs/48827970819) | Full-stack academic project; configuration check only, not full gameplay acceptance. |

## Applied ML labs

| Lab | Run and evidence | Limitations |
| --- | --- | --- |
| [Document Assistant](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/document-assistant) | [SciFact retrieval](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48807368453) · [Qwen evaluation](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48812428074) | 5,183 docs and 300 queries; negative generation results retained; dense/hybrid comparison cancelled. |
| [Recommendation System](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/recommendation-system) | [Cold-start evaluation](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48816040975) · [Browser acceptance](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48816357599) | Offline MovieLens 100K; no causal or live satisfaction claim. |
| [MLOps](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/mlops) | [Lifecycle](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48818171433) · [Container](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48818171440) | Small UCI Wine dataset, local single-operator registry; no live production monitoring. |
| [Computer Vision](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/computer-vision) | [Training](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48818852130) · [Robustness and UI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48820287120) | CNN accuracy falls to 45.85% under 3-pixel shift; softmax not calibrated; no real-world photo validation. |

Follow each lab README for local commands, dependencies and dataset terms. Model artifacts from CI may expire; retained JSON receipts and code remain in the repositories.

## Repository maintenance

Private coursework and competition workspaces remain private. The public repositories have a [redacted current-tree security audit](https://github.com/sayenooo/sayenooo.github.io/blob/main/reports/public-secret-audit-20261212.json), not a full history audit. The old Chess development key must not be reused. No private project data or credential values are published here.
