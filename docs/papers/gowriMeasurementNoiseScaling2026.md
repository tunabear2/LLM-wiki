---
type: paper
status: reference
rag_priority: high
updated: '2026-11-30'
tags:
- wiki/paper
---

# A measurement noise scaling law for cellular representation learning

## 기본 정보

- Citation key: `gowriMeasurementNoiseScaling2026`
- Item type: journal article
- Authors: G. Gowri; I. Sadalski; D. Raviv; P. Yin; J. Rosenfeld; A. Klein
- DOI: 10.1038/s42256-026-01332-7
- PMID: 43106790
- URL: [Link](https://doi.org/10.1038/s42256-026-01332-7)
- Source/date: Nature Machine Intelligence, published 2026-11-26; PubMed indexed 2026-11-29

## 1. 한 줄 요약

2,000개가 넘는 representation model 실험에서 measurement noise와 보존 정보 사이의 scaling law를 정의하고 single-cell transcriptomic model이 현재 SNR에서 noise-limited임을 보인다.

## 2. 왜 중요한가

Mutual information with auxiliary signals로 modality와 architecture를 비교하고 noise sensitivity와 model capacity를 분리했다. Transcriptomic Transformer는 VAE보다 noise에 강했지만 포화 성능은 낮아, 단순히 더 큰 model보다 sequencing depth와 noise regime에 맞춘 선택이 중요했다.

## 3. 내 연구에 연결할 점

Transplant scRNA-seq에서는 cell 수와 sequencing depth를 같은 resource axis에서 비교하고 count-thinning curve를 model별로 보고할 수 있다. Rare rejection state 성능이 depth 저하에 얼마나 민감한지 donor별로 측정해야 한다.

## 4. Bibliography

Gowri, G., et al. "A measurement noise scaling law for cellular representation learning." _Nature Machine Intelligence_, 2026. [https://doi.org/10.1038/s42256-026-01332-7](https://doi.org/10.1038/s42256-026-01332-7).
