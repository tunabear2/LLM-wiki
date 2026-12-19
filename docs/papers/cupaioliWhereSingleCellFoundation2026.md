---
type: paper
status: reference
rag_priority: high
updated: '2026-12-19'
tags:
- wiki/paper
---

# Where single-cell foundation models help: a public-data benchmark of annotation, in silico perturbation and gene regulatory inference

## 기본 정보

- Citation key: `cupaioliWhereSingleCellFoundation2026`
- Item type: preprint
- Authors: F. A. Cupaioli; I. Merelli
- DOI: 10.64898/2026.11.03.763968
- URL: [Link](https://doi.org/10.64898/2026.11.03.763968)
- Source/date: bioRxiv revised v5, 2026-12-06 (v1 posted 2026-11-04)

## 1. 한 줄 요약

여러 세대의 scFM과 task-matched baseline을 비교하자 cross-species annotation에는 이득이 있었지만 within-species annotation과 perturbation에서는 단순 설명과 replication 한계가 컸다.

## 2. 왜 중요한가

scGPT, Geneformer V1/V2, Nicheformer, scFoundation과 네 개의 newer FM을 annotation, zero-shot perturbation과 GRN inference에서 비교했다. Cross-species transfer는 강했지만 같은 species에서는 PCA와 비슷했고 replicate-level perturbation criterion은 81개 test 모두에서 충족되지 않았다. 반면 8개 중 7개 FM의 gene vector는 expression feature에 추가했을 때 independent K562 screen의 큰 knockdown effect 예측을 개선해, cell embedding과 gene prior의 가치를 분리해야 함을 보였다.

v5에서는 fmaudit 패키지를 공개하고, 세포주·일차 T세포·뇌 오가노이드 등을 포함한 벤치마크를 정리했다. 독립 K562 스크린에서 발현만 사용한 큰 효과 예측의 Spearman 상관은 0.26이었고, 개선된 일곱 모델의 유전자 벡터를 더하면 0.34–0.44였다.

## 3. 내 연구에 연결할 점

Rejection 분석에서는 donor·clone·library replication을 확보하고 PCA·raw-count·target-expression baseline을 유지해야 한다. FM의 이득은 cross-center·cross-species·low-data 같은 조건별로 분리 보고하는 것이 적절하다.

## 4. Bibliography

Cupaioli, F. A., and I. Merelli. "Where single-cell foundation models help: a public-data benchmark of annotation, in silico perturbation and gene regulatory inference." _bioRxiv_, 2026. [https://doi.org/10.64898/2026.11.03.763968](https://doi.org/10.64898/2026.11.03.763968).
