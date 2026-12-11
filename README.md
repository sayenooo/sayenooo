<img src="assets/profile-banner.svg" alt="Zhansaya Kenzhalieva — Applied AI and engineering portfolio" width="100%">

<p align="center">
  <a href="https://sayenooo.github.io/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-18324F?style=flat-square"/></a>
  <a href="https://sayenooo.github.io/resume/"><img alt="Resume" src="https://img.shields.io/badge/Resume-18324F?style=flat-square"/></a>
  <a href="https://www.linkedin.com/in/zhansaya-kenzhalieva-3aa95a450/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&amp;logo=linkedin&amp;logoColor=white"/></a>
  <a href="mailto:dearsayaaa@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Contact-18324F?style=flat-square"/></a>
</p>

<h1 align="center">Zhansaya Kenzhalieva</h1>

## AI / Machine Learning Engineering

Information Systems undergraduate at **KBTU**, with international exchange at **Sejong University, Seoul**. Focused on model development, rigorous evaluation, contextual AI and reliable ML systems. Open to junior ML/AI engineering roles and internships in Kazakhstan.

**[ML/AI Research Laboratory](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs)** — 18 AI-assisted labs with completed primary experiments (not all quality gates passed), source-linked benchmarks, reproducible protocols and retained negative findings.

## Applied ML research & engineering

| Area | Project | Evidence |
| :--- | :--- | :--- |
| **Predictive maintenance** | [HealthCar](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system) | Five component domains, ten studies · [Research report](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system/blob/main/docs/BDAPP_FINAL_RESEARCH_REPORT_20261201.md) · [Prototype](https://healthcar-telemetry.onrender.com/) |
| **Retrieval / RAG** | [Document Assistant](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/document-assistant) | SciFact hybrid nDCG@10 **0.6837** vs BM25 0.6641; cross-encoder did not improve hybrid · [Evaluation](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48842163571) |
| **Recommendation** | [MovieLens ranking](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/recommendation-system) | **93.23% Hit@10** on 192 eligible cold-start users with three seeds · [Benchmark](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48816040975) |
| **Deep learning / CV** | [PyTorch CNN](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/computer-vision) | **88.64%** vs 83.59% linear accuracy · [Robustness](DEMOS.md) |
| **ML systems** | [End-to-end MLOps](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/mlops) | Container inference and verified A → B → A rollback · [CI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48818171433) |
| **Transformer architecture** | [Causal decoder from scratch](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/transformer-from-scratch) | **100%** on 2,048 synthetic held-out recall contexts; frequency baseline 12.06% · [CI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48839298029). |
| **Language modeling** | [Tiny GPT](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/tiny-gpt) | 120,576 parameters; byte perplexity **11.35** vs bigram 12.33 · [CI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48840318809) |
| **Parameter-efficient tuning** | [SmolLM2 LoRA](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/lora-sentiment) | 1.35% trainable parameters; fresh SST-2 subset accuracy 50.39% base → 86.72% LoRA, TF-IDF 64.84% · [CI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48847872585); frozen adapter 79.30% on 256 IMDb examples without further training · [external evaluation](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48850526534). |
| **Statistical ML** | [GMM with EM](https://github.com/sayenooo/gmm-with-em-project) | 48 converged starts · [Reproduction](https://github.com/sayenooo/gmm-with-em-project/actions/runs/48834522386) |
| **Geospatial ML** | [Flight Trajectory Analysis](https://github.com/sayenooo/flight-trajectory-analysis) | 309 trajectories · [Geometry verification](https://github.com/sayenooo/flight-trajectory-analysis/actions/runs/48834584378) |

## ML systems and architecture studies

| Area | Research evidence |
| --- | --- |
| [ONNX / INT8](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/inference-optimization) | 74.11% smaller ONNX artifact, 0.14 percentage-point accuracy loss; INT8 did not beat ONNX FP32 latency. |
| [Distributed training](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/distributed-training) | Two CPU Gloo ranks; max parameter difference 2.38e-7 versus single process; no GPU scaling claim. |
| [Segmentation and detection](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/vision-localization) | Synthetic scenes: mask IoU 92.13%; strict AP75 only 4.27%. |
| [ViT / distillation](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/vision-distillation) | ViT 81.58% accuracy, fewer parameters than CNN; v1 distillation failed to improve student; three-seed v2 mean gain +0.356 pp, not consistent. |

| [Data-centric AI](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/data-centric-ai) | Five paired draws; 20% artificial label errors reduced mean accuracy by 15.07 pp on digits. |
| [Model serving](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/model-serving) | 2,304 local HTTP requests without errors or prediction mismatches; dynamic batching showed no convincing speedup · [CI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48851908468). Container acceptance pending. |

[All labs, exact protocols and limitations](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs).

## AI systems & software engineering

- [HealthCar IoT](https://github.com/sayenooo/HealthCar-IOT) — seven-layer architecture, historical telemetry replay, MQTT, ML inference and deterministic advisory policies.
- [ActivityMap](https://github.com/sayenooo/ActivityMap) — team software engineering project, mobile client, backend API, database rules; [main recovery CI](https://github.com/sayenooo/ActivityMap/actions/runs/48838090543).
- [Chess](https://github.com/sayenooo/chess) — additional full-stack academic project.

[Project evidence & reproduction](PROJECTS.md) · [Technical demos](DEMOS.md) · [Interactive portfolio](https://sayenooo.github.io/studio/)

## Technical toolkit

`Python` `SQL` `C++` `Java` `PyTorch` `scikit-learn` `TensorFlow` `NumPy` `pandas` `FastAPI` `PostgreSQL` `Docker` `GitHub Actions`

**Methods:** Classification, forecasting, anomaly detection, clustering, retrieval, recommender evaluation, model serving and validation.

## Education & awards

- **Kazakh-British Technical University** — BSc Information Systems (in progress)
- **Sejong University** — International exchange, Fall 2026
- **Queen Codes** — Second place

[Maintenance and verification snapshot](MAINTENANCE.md)

<sub>Academic research and AI-assisted learning prototypes, not commercial employment. Metrics are specific to each experiment; see the evidence guide for limitations and contributions.</sub>
