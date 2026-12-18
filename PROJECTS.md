# Engineering portfolio — evidence guide

Start with the [profile](README.md) or [AI Studio](https://sayenooo.github.io/studio/). The projects below are academic research and engineering work, distinct from the professional experience listed in my CV: ML Engineer Intern — Acredit (Jun–Dec 2026), credit risk modeling (PD, LGD, EAD), feature engineering and model validation. Project results describe their documented evaluation scope and do not by themselves establish production readiness. Contributions and methodology are documented in the respective projects.

[Technical demo collection and original visual evidence](DEMOS.md) · [Interview study guide](INTERVIEW_PREP.md)

## Review in five minutes

1. [HealthCar submission index](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system/blob/main/docs/BDAPP_RC4_SUBMISSION_INDEX_20261212.md) — academic research evidence, open acceptance gates.
2. [LoRA external evaluation](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48850526534) — frozen adapter tested on a separate IMDb subset.
3. [Advanced RAG benchmark](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48842163571) — lexical, dense, hybrid and reranked retrieval.
4. [ML systems case study](https://github.com/sayenooo/sayenooo.github.io/blob/main/labs/model-serving/CASE_STUDY.md) — model serving, observability and release experiments.

## Research and application projects

| Project | Reproduction / documentation | Scope and limits |
| --- | --- | --- |
| [HealthCar](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system) | [RC4 academic submission index](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system/blob/main/docs/BDAPP_RC4_SUBMISSION_INDEX_20261212.md) | Ten research tasks, independent physical-EV and full G5/G6 acceptance remain open; public web candidate is separate. |
| [HealthCar IoT](https://github.com/sayenooo/HealthCar-IOT) | [Course report](https://github.com/sayenooo/HealthCar-IOT/blob/main/semester/FINAL_REPORT.md) | Historical replay and synthetic cockpit separated; deterministic advisory policies, not LLM. |
| [ActivityMap](https://github.com/sayenooo/ActivityMap) | Repository README and team architecture | Mobile/backend team project; [main recovery CI](https://github.com/sayenooo/ActivityMap/actions/runs/48838090543) passed mobile, API and database jobs. Candidate post-update acceptance remains separate. |
| [Flight Trajectory Analysis](https://github.com/sayenooo/flight-trajectory-analysis) | Repository README and retained results | 309 accepted flights, 1,121,503 position observations; exploratory clustering. |
| [GMM with EM](https://github.com/sayenooo/gmm-with-em-project) | Repository README | NumPy EM, 48 reference initializations; not proof of global optimum. |
| [Chess](https://github.com/sayenooo/chess) | [Configuration CI](https://github.com/sayenooo/chess/actions/runs/48827970819) | Full-stack academic project; configuration check only, not full gameplay acceptance. |
| [CF-Agent](https://github.com/sayenooo/cf-agent) | [Evaluation report](https://github.com/sayenooo/cf-agent/blob/main/benchmarks/REPORT_V2.md) · [Acceptance](https://github.com/sayenooo/cf-agent/blob/main/docs/ACCEPTANCE.md) | Independent practice and code evaluation; 31 historical tasks, 261 authored inputs; scripted fixture results only, no live model quality study or automatic submissions. |

## Applied ML labs

[Standalone LLM project export candidates](https://github.com/sayenooo/sayenooo.github.io/blob/main/labs/STANDALONE_PROJECTS.md) — [offline packaging CI passed](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48867079633); [download source bundles](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48867079633/artifacts/16566530444). [Extracted LoRA runtime acceptance passed](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48867325043). Separate repositories and fresh ML benchmark acceptance remain pending.


| Lab | Run and evidence | Limitations |
| --- | --- | --- |
| [Document Assistant](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/document-assistant) | [SciFact retrieval](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48807368453) · [Qwen evaluation](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48812428074) | 5,183 docs and 300 queries; negative generation results retained; initial dense/hybrid run cancelled, later [separate retrieval benchmark](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48842163571) completed. |
| [Recommendation System](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/recommendation-system) | [Cold-start evaluation](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48816040975) · [Browser acceptance](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48816357599) | Offline MovieLens 100K; no causal or live satisfaction claim. |
| [MLOps](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/mlops) | [Lifecycle](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48818171433) · [Container](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48818171440) | Small UCI Wine dataset, local single-operator registry; no live production monitoring. |
| [Computer Vision](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/computer-vision) | [Training](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48818852130) · [Robustness and UI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48820287120) | CNN accuracy falls to 45.85% under 3-pixel shift; softmax not calibrated; no real-world photo validation. |

Follow each lab README for local commands, dependencies and dataset terms. Model artifacts from CI may expire; retained JSON receipts and code remain in the repositories.

## Applied ML research & engineering

| Area | Project | Evidence |
| :--- | :--- | :--- |
| **Predictive maintenance** | [HealthCar](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system) | Five component domains, ten studies · [Research report](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system/blob/main/docs/BDAPP_FINAL_RESEARCH_REPORT_20261201.md) · [Cockpit V3 — public demo](https://healthcar-iot-cockpit.onrender.com/v3/) |
| **Retrieval / RAG** | [Advanced RAG](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/advanced-rag) | SciFact hybrid nDCG@10 **0.6837** vs BM25 0.6641; cross-encoder did not improve hybrid · [Evaluation](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48842163571) |
| **Recommendation** | [MovieLens ranking](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/recommendation-system) | **93.23% Hit@10** on 192 eligible cold-start users with three seeds · [Benchmark](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48816040975) |
| **Deep learning / CV** | [PyTorch CNN](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/computer-vision) | **88.64%** vs 83.59% linear accuracy · [Robustness](DEMOS.md) |
| **ML systems** | [End-to-end MLOps](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/mlops) | Container inference and verified A → B → A rollback · [CI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48818171433) |
| **Transformer architecture** | [Causal decoder from scratch](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/transformer-from-scratch) | **100%** on 2,048 synthetic held-out recall contexts; frequency baseline 12.06% · [CI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48839298029). |
| **Language modeling** | [Tiny GPT](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/tiny-gpt) | 120,576 parameters; byte perplexity **11.35** vs bigram 12.33 · [CI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48840318809) |
| **Parameter-efficient tuning** | [SmolLM2 LoRA](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/lora-sentiment) | 1.35% trainable parameters; fresh SST-2 subset accuracy 50.39% base → 86.72% LoRA, TF-IDF 64.84% · [CI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48847872585); frozen adapter 79.30% on 256 IMDb examples without further training · [external evaluation](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48850526534). |
| **Statistical ML** | [GMM with EM](https://github.com/sayenooo/gmm-with-em-project) | 48 converged starts · [Reproduction](https://github.com/sayenooo/gmm-with-em-project/actions/runs/48834522386) |
| **Geospatial ML** | [Flight Trajectory Analysis](https://github.com/sayenooo/flight-trajectory-analysis) | 309 trajectories · [Geometry verification](https://github.com/sayenooo/flight-trajectory-analysis/actions/runs/48834584378) |

## ML systems and architecture studies

[Cloud inference deployment evidence](https://github.com/sayenooo/sayenooo.github.io/blob/main/labs/model-serving/RENDER_DEPLOYMENT.md) · [Live health](https://sayenooo-ml-inference-7i58.onrender.com/health) · [Public HTTPS CI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48871544770): free-tier Render deployment, six public checks passed. Authenticated cloud inference and durable monitoring remain pending; prior local Kubernetes and Prometheus tests are separate.

| Area | Research evidence |
| --- | --- |
| [ONNX / INT8](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/inference-optimization) | 74.11% smaller ONNX artifact, 0.14 percentage-point accuracy loss; INT8 did not beat ONNX FP32 latency. |
| [Distributed training](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/distributed-training) | Two CPU Gloo ranks; max parameter difference 2.38e-7 versus single process; no GPU scaling claim. |
| [Segmentation and detection](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/vision-localization) | Synthetic scenes: mask IoU 92.13%; strict AP75 only 4.27%. |
| [ViT / distillation](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/vision-distillation) | ViT 81.58% accuracy, fewer parameters than CNN; v1 distillation failed to improve student; three-seed v2 mean gain +0.356 pp, not consistent. |
| [Data-centric AI](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/data-centric-ai) | Five paired draws; 20% artificial label errors reduced mean accuracy by 15.07 pp on digits. |
| [End-to-end ML systems case study](https://github.com/sayenooo/sayenooo.github.io/blob/main/labs/model-serving/CASE_STUDY.md) | Two local 2,304-request benchmarks; Docker, Prometheus/Grafana, staged kind rollout/undo and separate ASGI release gates verified. Batching benefit varies; [Local HPA acceptance](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48858281142): 1→3→1 ready replicas, 93,141 successful synthetic requests, no client-reported errors. |

[All labs, exact protocols and limitations](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs).


## Complete laboratory index

[All 18 labs](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs) includes the authoritative machine-readable benchmark index. Individual receipts establish specific results; they are not a claim that every quality target passed.

## Repository maintenance

Private coursework and competition workspaces remain private. The public repositories have a [redacted current-tree security audit](https://github.com/sayenooo/sayenooo.github.io/blob/main/reports/public-secret-audit-20261212.json), not a full history audit. The old Chess development key must not be reused. No private project data or credential values are published here.
