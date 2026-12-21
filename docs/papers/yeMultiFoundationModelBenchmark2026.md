---
type: paper
status: reference
rag_priority: high
updated: '2026-12-21'
tags:
- wiki/paper
---

# Multi-Foundation Model Benchmark for Bulk RNA-seq Deconvolution

## 기본 정보

- Citation key: `yeMultiFoundationModelBenchmark2026`
- Item type: software / 공개 벤치마크
- Author: Rui Ye
- Source/date: [GitHub](https://github.com/RainyEricYe/bulkgpt-deconvolution-benchmark), 2026 · [확인한 버전 f949f6b](https://github.com/RainyEricYe/bulkgpt-deconvolution-benchmark/tree/f949f6b6a674d50e3c85fb8132a2eaa7504fd186)
- 자료: [평가 지표 CSV](https://github.com/RainyEricYe/bulkgpt-deconvolution-benchmark/blob/f949f6b6a674d50e3c85fb8132a2eaa7504fd186/paper/tidy_metrics.csv) · [벤치마크 데이터](https://huggingface.co/datasets/yeruihku/bulkgpt-data)
- 주 카테고리: [Bulk RNA-seq](bulk-rna-seq.md)

## 1. 한 줄 요약

동일한 데이터에서 기존 회귀법, 단일세포 모델의 임베딩을 이용한 회귀, scGPT의 LoRA 미세조정 등을 비교할 수 있는 공개 코드와 평가 자료다. 저장소의 인용 정보는 소프트웨어로 등록돼 있다.

## 2. 연구 질문

합성한 pseudobulk에서 학습한 세포 비율 예측기가 실제 bulk에서도 잘 작동하는가? 같은 참조 자료를 쓸 때 모델의 가중치를 고정한 경우와 미세조정한 경우의 차이는 얼마나 큰가?

## 3. 데이터와 방법

저장소 README 기준으로 73개 방법과 42개 평가 데이터셋을 다룬다.

| 구분 | 구성 | 확인할 점 |
| --- | --- | --- |
| Pseudobulk 30개 | CELLxGENE 10개, Tabula Sapiens 20개 | 단일세포를 섞어 만든 비율을 얼마나 잘 복원하는가 |
| 실제 bulk 12개 | 혈액, 뇌, 망막 등 | 측정 플랫폼과 참조 자료가 바뀌어도 성능이 유지되는가 |
| 모델 비교 | scGPT, Geneformer, STACK, TranscriptFormer, scFoundation, BulkFormer 등 | 임베딩과 후속 회귀 모델의 효과를 구분할 수 있는가 |

## 4. 결과를 읽는 법

[평가 방식](https://github.com/RainyEricYe/bulkgpt-deconvolution-benchmark/blob/main/docs/evaluation_paradigms.md)과 [데이터셋 간 전이 실험](https://github.com/RainyEricYe/bulkgpt-deconvolution-benchmark/blob/main/docs/cross_dataset_experiments.md)을 함께 본다. 예를 들어 Altman 시료를 서로 다른 참조 자료와 짝지은 세 조건이 있어 실제 bulk 12개를 독립 코호트 12개로 세면 안 된다.

## 5. 한계

공개 저장소에서 확인한 실험 범위다. 동료심사를 거친 논문과 연결되는 DOI는 확인하지 못했다. 실제 microarray에서 scFM을 검증했다는 근거로도 사용하기 어렵다.

## 6. 재현 또는 활용 포인트

- [DECONVersation](okuDECONVersationSingleCell2026.md)과 비교할 때 같은 세포 유형, 같은 참조 시료, 같은 평가 대상을 사용한다.
- 실제 bulk와 pseudobulk의 결과를 분리하고, 같은 시료에 참조만 바꾼 실험은 짝지어 비교한다.
- 고정 임베딩을 쓸 때도 후속 회귀가 어떤 라벨을 보고 학습했는지 기록한다.

## 7. Transcriptomics·신장이식 연구와의 연결

동일한 신장 생검 코호트에 서로 다른 신장 단일세포 참조를 적용하면 참조 선택에 따른 오차를 비교할 수 있다. Microarray 실험은 [Kamali 등의 벤치마크](kamaliBenchmarkingCellType2026.md)를 기준으로 따로 설계한다.

## 8. 관련 키워드

- Bulk RNA-seq deconvolution
- Frozen embeddings
- scGPT LoRA
- Cross-dataset generalization

## 9. Bibliography

Ye R. _Multi-Foundation Model Benchmark for Bulk RNA-seq Deconvolution_. 2026. [GitHub 소프트웨어 및 벤치마크](https://github.com/RainyEricYe/bulkgpt-deconvolution-benchmark).
