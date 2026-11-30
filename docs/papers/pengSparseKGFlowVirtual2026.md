---
type: paper
status: reference
rag_priority: high
updated: '2026-11-30'
tags:
- wiki/paper
---

# SparseKG-Flow: A Virtual Cell Generative Architecture Unifying Structural Causal Models and Knowledge Graph Priors for Single-Cell Drug Perturbation Prediction

## 기본 정보

- Citation key: `pengSparseKGFlowVirtual2026`
- Item type: journal article
- Authors: C. Peng; M. Gao; X. Li; K. Zhang; H. Duan; H. H. Y. Tong; Y. Mu; J. Guo
- DOI: 10.1002/advs.78922
- PMID: 43079208
- URL: [Link](https://doi.org/10.1002/advs.78922)
- Source/date: Advanced Science, published 2026-11-24; PubMed indexed 2026-11-25

## 1. 한 줄 요약

SparseKG-Flow는 sparse drug-effect encoder, drug–target–pathway graph adapter와 mechanism-guided flow decoder를 결합해 unseen drug·cell type의 single-cell response를 생성한다.

## 2. 왜 중요한가

Tahoe-100M의 new-drug와 new-cell split에서 비교 model보다 높은 correlation과 held-out-drug top-gene recovery를 보고했고 knowledge adapter가 OOD 성능에 가장 크게 기여했다. 다만 환자 data transfer는 ovarian-cancer cohort의 frozen-model 평가로 제한된다.

## 3. 내 연구에 연결할 점

Rejection 면역억제제·cytokine 조합의 후보 생성에 참고할 수 있지만 cancer panel에서 renal immune·tubular state로의 외삽은 검증되지 않았다. Donor·drug·cell-type 동시 holdout과 measured ex vivo response가 필요하다.

## 4. Bibliography

Peng, C., et al. "SparseKG-Flow: A Virtual Cell Generative Architecture Unifying Structural Causal Models and Knowledge Graph Priors for Single-Cell Drug Perturbation Prediction." _Advanced Science_, 2026. [https://doi.org/10.1002/advs.78922](https://doi.org/10.1002/advs.78922).
