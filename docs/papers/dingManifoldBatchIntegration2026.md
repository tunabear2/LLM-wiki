---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-13'
tags:
- wiki/paper
- paper/scrna-seq
---

# Manifold-Based Alignment and Integration of Multi-Batch High-Dimensional Noisy Data: A Diffusion Perspective

## 기본 정보

- Citation key: `dingManifoldBatchIntegration2026`
- Item type: preprint
- Authors: Xiucai Ding, Chao Shen, Hau-Tieng Wu
- Source: arXiv preprint v1, 2026-12-07
- Original: [arXiv:2612.12142](https://arxiv.org/abs/2612.12142)
- 주 카테고리: `scRNA-seq`

## 1. 한 줄 요약

Batch 간 유사도만으로 diffusion embedding을 만들어 공통 cell type 구조를 드러내는 통합 방법이다.

## 2. 연구 질문

Batch별 기하학적 변형과 잡음이 있는 고차원 데이터에서, 여러 batch가 공유하는 저차원 구조를 회복할 수 있는가?

## 3. 데이터와 방법

Batch 내부 유사도 블록을 0으로 두고, 배치 간 유사도에 batch 크기별 가중치를 적용해 Markov transition matrix를 구성한다. Spectral embedding으로 여러 batch를 정렬한다. Simulation과 10x 3′/5′ PBMC, scIB의 9-batch human pancreas 자료에서 평가했다.

## 4. 핵심 결과

- Simulation에서 scale과 rotation 차이를 줄이고 batch 간 대응 및 clustering을 개선했다. PBMC에서는 주요 비교법과 비슷했다.
- Pancreas benchmark에서는 모든 batch에 공통인 4개 endocrine cell type을 사용한 분석에서 cell type 구조를 잘 회복했다.

## 5. 한계

공통 manifold 가정이 핵심이다. Pancreas 평가는 공유 cell type으로 제한했으므로 일부 기관이나 조건에만 나타나는 세포군에서의 생물학적 신호 보존은 별도 평가가 필요하다.

## 6. 재현 또는 활용 포인트

기관·chemistry별 mixing과 marker·cell type 보존을 함께 측정한다. 일부 batch에만 있는 집단을 의도적으로 남긴 평가를 추가한다.

## 7. Transcriptomics·신장이식 연구와의 연결

기술이나 센터가 다른 kidney atlas의 공통 cell type을 정렬하는 비교법이다. Rejection에서만 보이는 면역·세뇨관 상태가 통합 후에도 분리되는지 확인할 수 있다.
