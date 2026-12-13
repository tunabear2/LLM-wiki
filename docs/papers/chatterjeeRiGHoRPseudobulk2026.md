---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-13'
tags:
- wiki/paper
- paper/scrna-seq
---

# RiGHoR: A Robust Statistical Framework for Detecting Celltype-specific gene expression alteration in Multi-sample Single-cell Studies

## 기본 정보

- Citation key: `chatterjeeRiGHoRPseudobulk2026`
- Item type: preprint
- Authors: S. Chatterjee, S. Meshram, M. Li, G. Arunkumar, A. Fadikar
- Source: bioRxiv preprint v1, 2026-12-10
- Original: [10.64898/2026.12.08.772307](https://doi.org/10.64898/2026.12.08.772307)
- 주 카테고리: `scRNA-seq`

## 1. 한 줄 요약

Donor별 pseudobulk의 불균등 분산과 이상치에 대응하는 유전자별 적응형 순위 회귀로 cell type별 발현 차이를 검정한다.

## 2. 연구 질문

Cell type별 관측 세포 수나 library 크기가 크게 다른 multi-donor sc/snRNA-seq에서, donor를 추론 단위로 유지하면서 FDR과 검정력을 확보할 수 있는가?

## 3. 데이터와 방법

Donor×cell type으로 발현을 집계한 뒤, 잔차의 비대칭과 꼬리 두께에 맞춘 유전자별 순위 점수로 회귀한다. Donor 수, 표본당 cell 수, 군 비율, 이분산을 바꾼 simulation과 Alzheimer disease snRNA-seq에서 기존 cell-level·pseudobulk 방법과 비교했다.

## 4. 핵심 결과

- 저자 simulation에서 type I error와 FDR을 안정적으로 유지하면서 비교법 대비 경쟁력 있는 검정력을 보였다. 다군 및 연속형 노출도 평가했다.
- 실제 자료의 astrocyte 분석에서 다른 비교법이 검출하지 못한 발현 연관도 보고했다.

## 5. 한계

FDR과 검정력의 비교는 해당 simulation 설정에 의존한다. 실제 자료에서 방법 간 차이는 ground truth가 없으므로 추가 검출을 독립 자료에서 검증해야 한다.

## 6. 재현 또는 활용 포인트

공개 [RiGHoR R 패키지](https://github.com/QuireMatics/RiGHoR)와 표준 pseudobulk 방법을 같은 donor split에서 비교한다. Cell 수가 적은 cell type은 별도 층으로 보고한다.

## 7. Transcriptomics·신장이식 연구와의 연결

Rejection군과 대조군의 생검 조직량, 세포 회수율이 다를 때 면역·세뇨관 cell type별 DEG의 민감도 분석에 사용할 수 있다.
