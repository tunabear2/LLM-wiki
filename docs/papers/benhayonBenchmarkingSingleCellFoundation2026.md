---
type: paper
status: reference
rag_priority: high
updated: '2026-12-17'
tags:
- wiki/paper
---

# Benchmarking Single-Cell Foundation Models Reveals an Advantage in the Low-Data Regime for Cell-Type and Disease-State Prediction

## 기본 정보

- Citation key: `benhayonBenchmarkingSingleCellFoundation2026`
- Item type: preprint
- Authors: H. Benhayon; M. M. Danziger; D. Ben-Zvi; M. Rosen-Zvi
- DOI: 10.64898/2026.10.12.758421
- URL: [Link](https://doi.org/10.64898/2026.10.12.758421)
- Source/date: bioRxiv v1, posted 2026-10-12

## 1. 한 줄 요약

질병 상태 예측 82개 데이터셋과 세포 유형 분류 65개 데이터셋에서 scFM의 이점은 클래스당 라벨이 약 100개(10²) 이하로 적을 때 두드러졌다.

## 2. 왜 중요한가

Full-data에서는 log-normalized count가 cell-type task에서 가장 좋은 foundation model보다 강했고 disease task에서도 비슷했지만, 소수 label 조건에서는 TranscriptFormer-Sapiens가 두 task 모두에서 우세했다. scFM의 적용 가치를 data regime별로 분리한 대규모 zero-shot benchmark다.

연구진은 [원문](https://www.biorxiv.org/content/10.64898/2026.10.12.758421v1.full)에서 같은 로지스틱 회귀 분류기로 로그 정규화 발현값, PCA, 사전학습 임베딩을 비교했다. 위 표본 수는 라벨이 있는 세포 수를 가리킨다. 이식 환자 100명을 기준으로 같은 효과가 생긴다는 뜻은 아니다.

## 3. 내 연구에 연결할 점

희귀 rejection subtype이나 제한된 biopsy label에서 TranscriptFormer embedding의 sample-efficiency를 평가할 근거다. Label 수별 learning curve, donor-level split, class imbalance와 raw-count/PCA baseline을 함께 보고해야 한다.

[Project · 발현값과 임베딩 비교](../project/index.md#embeddings)

## 4. Bibliography

Benhayon, H., M. M. Danziger, D. Ben-Zvi, and M. Rosen-Zvi. "Benchmarking Single-Cell Foundation Models Reveals an Advantage in the Low-Data Regime for Cell-Type and Disease-State Prediction." _bioRxiv_, 2026. [https://doi.org/10.64898/2026.10.12.758421](https://doi.org/10.64898/2026.10.12.758421).
