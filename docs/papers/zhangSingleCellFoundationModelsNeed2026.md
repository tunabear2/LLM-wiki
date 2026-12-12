---
type: paper
status: reference
rag_priority: high
updated: '2026-12-12'
tags:
- wiki/paper
---

# Do single-cell foundation models need 512 dimensions for one number?

## 기본 정보

- Citation key: `zhangSingleCellFoundationModelsNeed2026`
- Item type: preprint
- Authors: L. Zhang; Y. Yang; S. Z. Li
- DOI: 10.64898/2026.11.24.768376
- arXiv: [2611.40040](https://arxiv.org/abs/2611.40040)
- URL: [Link](https://doi.org/10.64898/2026.11.24.768376)
- Source/date: bioRxiv v1, posted 2026-11-26

## 1. 한 줄 요약

Single-cell Transformer의 고차원 count embedding 대부분을 저차원 value track과 선형 통계로 대체할 수 있어 representation readout이 depth·gene frequency 같은 단순 요인을 반영할 수 있음을 보인다.

## 2. 왜 중요한가

Controlled Transformer에서는 4차원 value track이 masked-prediction 이득을 거의 보존했고, rank와 standardized magnitude 두 feature가 scGPT에 graft됐을 때 annotation을 유지했다. Attribution·attention·dictionary·probe 결과가 실제 output에 덜 중요한 depth나 hub 구조를 강조할 수 있다는 matched-control 경고도 제시한다.

## 3. 내 연구에 연결할 점

Rejection embedding을 해석할 때 library depth, detected-gene 수와 cell type 같은 저차원 설명이 성능을 얼마나 대체하는지 먼저 측정해야 한다. HLA·IFN program의 해석은 count-thinning과 depth-matched control 뒤에도 유지되는지 확인해야 한다.

## 4. Bibliography

Zhang, L., Y. Yang, and S. Z. Li. "Do single-cell foundation models need 512 dimensions for one number?" _bioRxiv_, 2026. [https://doi.org/10.64898/2026.11.24.768376](https://doi.org/10.64898/2026.11.24.768376).
