# ML/AI engineering — interview preparation

Practice guide for the four selected portfolio projects. These are study notes and suggested explanations of AI-assisted project evidence, not a record of independent implementation or demonstrated interview proficiency. Explain only work you can reproduce and defend; distinguish your own contributions from generated code and team work. General theory below is study material, not additional experimental evidence.

## 1. HealthCar — applied ML and time series

[Exact RC4 research report](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system/blob/255e71f1c5a6f496adb387e33d8495c25c266bb7/docs/BDAPP_FINAL_RESEARCH_REPORT_20261201.md) · [Submission evidence](https://github.com/sayenooo/ev-health-monitoring-and-predictive-maintenance-system/blob/main/docs/BDAPP_RC4_SUBMISSION_INDEX_20261212.md)

**60-second explanation to practice:** HealthCar is a research prototype studying monitoring and prediction for five EV component domains. Source-specific experiments compare estimates and forecasts to references, then normalize outputs into a source-aware contract. For example, 120-second coolant-temperature MAE is 0.602 °C versus persistence 0.914 °C. Several fault-detection and forecasting candidates failed their intended gates. The project validates reproducible execution, not reliable fault diagnosis on unseen physical EVs.

| Interview question | Answer outline |
| --- | --- |
| Why not train one model across all five domains? | Measurements, physical units, assets and outcomes are incompatible. Normalize result contracts, not unrelated observations into a fictitious vehicle. |
| How prevent leakage? | Split by whole trips, devices, physical assets or chronology as appropriate. Fit and tune inside training/development only; charging history must be strictly available before prediction. |
| Why compare against persistence? | It predicts the latest measured value. Strong temporal autocorrelation makes it a demanding reference. A more complex model must justify itself. |
| What is the relative MAE reduction at 120 s? | (0.914 - 0.602) / 0.914 = 34.1%. MAE retains degrees Celsius; it is not a failure-detection accuracy. |
| Why is ROC-AUC alone insufficient for Battery A? | Ranking over thresholds does not establish recall and false-positive rate at the deployed threshold. v14 development recall 63.33%, 62.50%, 66.67% all miss 70%. |
| What is still missing? | Independent compatible diagnosed EV cohort, physical fault labels and full acceptance; lab bearings/IGBTs are not field vehicle validation. Charging termination codes are not physical failure. |

**Hands-on practice:** reproduce MAE and recall/FPR from a small invented set; sketch group-aware split and chronological features; explain why overlapping windows must stay in the same group. Read the actual task adapter and identify what happens when a required field is unavailable. Do not claim completion before personally doing the exercise.

## 2. LoRA — parameter-efficient adaptation

[Lab protocol and all three results](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/lora-sentiment) · [v2 CI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48847872585) · [IMDb CI](https://github.com/sayenooo/sayenooo.github.io/actions/runs/48850526534)

**60-second explanation to practice:** SmolLM2-135M is adapted for constrained binary sentiment classification through next-token A/B logits. Compare two LoRA configurations and TF-IDF logistic regression with development-only selection. The selected rank-16 attention adapter updates 1,843,200 of 136,358,208 parameters; fresh SST-2 subset accuracy is 86.72%. The same frozen adapter reaches 79.30% on a separately sourced balanced IMDb subset, versus 50.39% base and 62.50% TF-IDF. This is not a general instruction-tuning benchmark.

| Interview question | Answer outline |
| --- | --- |
| What does LoRA change mathematically? | For a frozen matrix W of shape d_out × d_in, add (alpha/r) BA with B of shape d_out × r and A of shape r × d_in. Train r(d_in+d_out) adapter parameters, not the full matrix. |
| How was the selected configuration chosen? | Compare q/v rank 8 and q/k/v/o rank 16 over three epochs using 512 train and 128 dev examples. Choose by dev macro F1 then lower cross-entropy. No test-based selection. |
| Did rank alone cause improvement? | No. Target projections and learning rates differ; v1 also differs in training budget and scored examples. A controlled rank-only ablation would fix everything else. |
| Why is macro F1 useful? | It averages class F1 equally and exposes failure on one class. On IMDb, base predicts almost all reviews negative (positive recall 1/128). |
| Why test IMDb with frozen weights? | Test transfer to a different dataset without adaptation. Exact normalized full-review matches excluded, but substring and foundation pretraining overlap cannot be ruled out. |
| What is the truncation caveat? | 247/256 IMDb reviews exceeded the 75 review-token budget. Classical baseline saw full reviews. Compare whole configurations, not an isolated architecture effect. |

**Hands-on practice:** implement a small frozen linear layer plus low-rank update in PyTorch and check gradients; calculate trainable parameters for a 768×768 matrix at rank 8 (12,288 vs 589,824); derive accuracy from IMDb confusion matrix [[95,33],[20,108]]; explain CE on two logits. Then reproduce a small subset of the actual training script.

## 3. Advanced RAG — retrieval evaluation

[Lab protocol](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/advanced-rag) · [SciFact receipt](https://github.com/sayenooo/sayenooo.github.io/blob/main/labs/advanced-rag/reports/scifact-retrieval-20261212.json)

**60-second explanation to practice:** Compare BM25, normalized MiniLM cosine similarity, reciprocal rank fusion and TinyBERT cross-encoder reranking on 5,183 SciFact abstracts and 300 official test queries. Hybrid RRF has observed nDCG@10 0.6837 vs 0.6641 BM25; reranking reduces it to 0.6657. This is retrieval evidence only. Generation failures in the Document Assistant are retained separately.

| Interview question | Answer outline |
| --- | --- |
| BM25 versus dense retrieval? | BM25 scores lexical term matches with IDF, frequency saturation and length normalization. Dense retrieval uses vector similarity and can match semantic paraphrases. Neither universally dominates. |
| What is cosine similarity? | Dot product divided by both vector norms; with unit-normalized embeddings it is the dot product. |
| How does RRF work? | Sum 1/(k + rank) across rankings, treating absent items as zero contribution. Here k=60, depth 100. It avoids direct score-scale alignment. |
| Why use a cross-encoder after retrieval? | It scores query and document jointly but costs more per pair. Here it reranks the first 20 fused candidates. It cannot recover a missing candidate. |
| What do nDCG and Recall measure? | nDCG@10 discounts relevance at lower ranks and normalizes by ideal ranking. Recall@100 measures how many judged relevant documents are retrieved. Neither measures factual generation. |
| Why not keep the reranker? | Observed hybrid nDCG .683712 falls to .665710 after reranking. Reranked-minus-BM25 descriptive bootstrap interval includes zero. Choose future methods on development data and confirm independently. |

**Hands-on practice:** implement RRF over two short ranked lists; compute binary DCG@3 using 1/log2(rank+1), then normalize; compare Recall@10 with MRR; inspect one retrieval failure and separate missing evidence from ranking failure. Do not treat the already inspected SciFact test as fresh after tuning.

## 4. End-to-end ML systems — serving and release engineering

[Case study](https://github.com/sayenooo/sayenooo.github.io/blob/main/labs/model-serving/CASE_STUDY.md) · [Serving source](https://github.com/sayenooo/sayenooo.github.io/tree/main/labs/model-serving)

**60-second explanation to practice:** Export a frozen Fashion-MNIST MLP to ONNX FP32 and dynamic INT8, gate quality and artifact size, and exercise bounded inference with FastAPI. Two local HTTP runs each complete 2,304 measured requests; batching effects differ between runs. Separate Docker, monitoring, Kubernetes rollout and ASGI release tests verify scoped behavior. A separate free-tier Render demonstration passed six public HTTPS checks; local real-model HTTP tests matched 32/32 synthetic predictions. Authenticated cloud parity and durable monitoring remain pending. No production SLA or integrated distributed canary is claimed.

| Interview question | Answer outline |
| --- | --- |
| Why quantize? | Reduce model bytes and potentially compute cost. INT8 artifact is 74.11% smaller, but latency need not improve; measure hardware-specific accuracy and speed. |
| Why can batch size change INT8 predictions? | Dynamic activation quantization may depend on the inputs used to estimate scaling. Observed INT8 changes across batches and runs require testing actual serving shapes; precise cross-run cause remains unisolated. |
| Why use bounded queues and deadlines? | Prevent unbounded pending work and report saturation explicitly (503). Deadlines (504) limit waiting, but cannot necessarily interrupt a running kernel. |
| Why did batching not always improve throughput? | Small compute cost, serialization, scheduling, queue waiting and runner variation matter. Compare repeated runs with fixed hardware, warmup, workload and order. |
| How are latency and error alerts defined? | Demonstration rolling 5-minute windows, minimum 20 observations; handler p95 >250 ms or eligible response error ratio >1% for one minute; separate scrape-down alert. Not a production SLA. |
| What differs between Kubernetes rollback and model canary? | Kubernetes test changes scheduler configuration on same FP32 model and uses scripted undo after corrupt model failure. Separate ASGI router tests FP32/INT8 with deterministic 20% buckets and runtime fallback. Not a distributed canary. |

**Hands-on practice:** explain p50 vs p95 vs p99; implement a bounded asyncio queue with a timeout; draw the separate release and deployment paths; derive why 100m CPU request × 60% = 60m target average per pod; compute the idealized HPA formula ceil(current replicas × observed/target utilization), then explain stabilization and missing metrics. Run the actual local service, inspect logs, and practice changing one request-validation test.

## Self-assessment

For each project, score the six questions from 0 (cannot explain) to 2 (can explain, derive and defend without notes). A score of 10/12 plus completion of the practical exercise is a suggested personal readiness goal, not a credential. Repeat without AI assistance. Record errors and re-study underlying concepts. Keep a separate contribution note: what you personally implemented, reproduced, tested, or only organized with AI assistance.

Suggested schedule: one project per study session, 15 minutes reading, 20 minutes explanation from memory, 30 minutes coding, 10 minutes review. Practice English answers, then explain the same concepts in your preferred language. The [project evidence guide](PROJECTS.md) is the authoritative navigation starting point.
