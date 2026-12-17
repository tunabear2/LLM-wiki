---
type: paper
status: reference
rag_priority: high
updated: '2026-12-17'
tags:
- wiki/paper
- research/single-cell-foundation-model
---

# Zero-shot evaluation reveals limitations of single-cell foundation models

추가 학습 없이 얻은 Geneformer와 scGPT의 세포 임베딩은 세포 유형을 구분하고 배치 효과를 줄이는 과제에서 단순한 발현 기반 방법보다 항상 유리하지는 않았다.

## 기본 정보

- Kasia Z. Kedzierska, Lorin Crawford, Ava P. Amini, Alex X. Lu · _Genome Biology, 2025, 26, 101_
- [DOI 10.1186/s13059-025-03574-x](https://doi.org/10.1186/s13059-025-03574-x) · [PubMed 40251685](https://pubmed.ncbi.nlm.nih.gov/40251685/)
- Citation key: `kedzierskaZeroShotEvaluation2025`

## 비교 설계

췌장, 말초혈액 단핵세포 두 자료, 면역세포 아틀라스, 다장기 아틀라스로 구성된 사람 데이터셋 5개를 사용했다. 두 foundation model의 가중치는 고정했다. 비교 대상으로 고변이 유전자(HVG) 2,000개의 발현값과 각 데이터셋에 맞춰 학습한 scVI 및 Harmony를 사용했다.

## 결과를 읽는 방법

- [그림 1B](https://pmc.ncbi.nlm.nih.gov/articles/PMC12007350/#Fig1)에서 세포 유형이 얼마나 잘 구분되는지 평가했다. 전반적으로 HVG, scVI, Harmony가 강했고, 약 1만 2천 개 세포가 포함된 PBMC 데이터에서는 scGPT가 앞섰다.
- 그림 1E의 배치 통합 성능은 데이터와 평가 차원에 따라 달라졌다. 기술적 차이와 기증자 차이가 함께 있을 때 어느 변이를 남길 것인지가 특히 중요하다.

## 신장이식 연구와의 연결

라벨을 전혀 쓰지 않는 군집화와 소수의 라벨로 분류기를 학습하는 실험은 평가 목적이 다르다. 이 결과와 [소수 라벨 비교](benhayonBenchmarkingSingleCellFoundation2026.md)를 함께 읽으면 조건별 차이를 확인할 수 있다. 환자 예후 예측에서는 같은 환자 분할로 발현값과 임베딩을 비교해야 한다.

[저자 공개 평가 코드](https://github.com/microsoft/zero-shot-scfoundation)

## 관련 문서

[Project · 발현값과 foundation model 임베딩](../project/index.md#embeddings) · [scGPT 임베딩과 발현값 직접 비교](jeongScStylingQuantileBased2026.md)
