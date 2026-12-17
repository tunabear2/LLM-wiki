---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-17'
tags:
- wiki/paper
---

# Accessible and reproducible deployment reveals the practical boundaries of single-cell foundation models

## 기본 정보

- Citation key: `houAccessibleReproducibleDeployment2026`
- Item type: preprint
- Authors: Siyu Hou; Penghui Yang; Wenjing Ma; Jinxi Xiang; Jade Xiaoqing Wang; Hui Wan; Ying Ma; Xiang Zhou
- DOI: 10.64898/2026.01.06.698060
- URL: [Link](https://www.biorxiv.org/content/10.64898/2026.01.06.698060v2)
- Source/date: bioRxiv revised v2, posted 2026-09-02

## 1. 한 줄 요약

통합·자동화 deployment framework로 13개 scFM과 전통 방법을 약 100개 dataset에서 비교해, 규모와 복잡성이 일관된 downstream 우위를 보장하지 않음을 확인한다.

## 2. 왜 중요한가

이번 v2는 peer review 후 분석·실험·그림·해석을 크게 보강하고 제목도 변경했다. Heterogeneous preprocessing와 software environment를 표준화해 zero/few-shot, fine-tuning과 dataset별 성능을 재현 가능하게 비교하며 scFM의 실용적 경계를 제시한다.

[v2 본문](https://www.biorxiv.org/content/10.64898/2026.01.06.698060v2.full)에서 클래스당 한 세포에만 라벨이 있을 때, 로지스틱 회귀로 구한 희귀 세포 유형(비율 1% 미만)의 재현율은 UCE 0.68, scFoundation 0.65, PCA 0.61이었다. 라벨이 늘수록 차이가 줄었다. 여기서 비교한 PCA는 발현값을 선형으로 압축한 기준선이다.

## 3. 내 연구에 연결할 점

Rejection cohort에서 model별 전처리 차이를 pipeline으로 고정하고, low-label 조건과 cross-center transfer를 PCA·task-specific baseline과 함께 비교해야 한다. 큰 모델을 선택하기 전에 계산비용과 재현성을 동일한 protocol에서 평가할 근거다.

[Project · 발현값과 임베딩 비교](../project/index.md#embeddings)

## 4. Bibliography

Hou, Siyu, Penghui Yang, Wenjing Ma, Jinxi Xiang, Jade Xiaoqing Wang, Hui Wan, Ying Ma, and Xiang Zhou. "Accessible and reproducible deployment reveals the practical boundaries of single-cell foundation models." _bioRxiv_, revised 2026. [https://doi.org/10.64898/2026.01.06.698060](https://doi.org/10.64898/2026.01.06.698060).
