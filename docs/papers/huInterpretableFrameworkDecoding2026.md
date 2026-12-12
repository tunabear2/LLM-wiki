---
type: paper
status: reference
rag_priority: high
updated: '2026-12-12'
tags:
- wiki/paper
---

# An interpretable framework for decoding transcriptomic foundation models

## 기본 정보

- Citation key: `huInterpretableFrameworkDecoding2026`
- Item type: preprint
- Authors: Y. Hu; Z. Wen; Y. H. Liu; W. Yuan; H. Qin; Z. Lin; D. Klindt; H. Yang; O. Carja; X. M. Zhou
- DOI: 10.64898/2026.11.16.767062
- URL: [Link](https://doi.org/10.64898/2026.11.16.767062)
- PMID: [43134322](https://pubmed.ncbi.nlm.nih.gov/43134322/)
- Source/date: bioRxiv revised v2, 2026-11-25; PubMed indexed 2026-12-04

## 1. 한 줄 요약

interpreTFM은 scGPT·Geneformer·C2S-scale의 layer activation을 sparse autoencoder로 분해하고 held-out gene과 재초기화 model을 이용해 concept 해석의 실제 일반화를 검증한다.

## 2. 왜 중요한가

Known-gene token에서는 많은 concept feature가 보였지만 whole-gene holdout의 concept F1은 낮았고 재초기화 model도 일부 결과를 재현했다. Learned concept 정보는 개별 sparse feature보다 hidden dimension 전체에 분산됐으며, cell·niche 설명은 measured panel의 정보 범위를 크게 넘지 못했다.

## 3. 내 연구에 연결할 점

Rejection niche 해석에서 named SAE feature를 바로 mechanism으로 읽지 말고 held-out gene, randomized model과 expression-only niche를 대조해야 한다. Donor·center 반복성과 transcript spillover를 함께 확인하는 해석 감사 틀로 유용하다.

## 4. Bibliography

Hu, Y., et al. "An interpretable framework for decoding transcriptomic foundation models." _bioRxiv_, 2026. [https://doi.org/10.64898/2026.11.16.767062](https://doi.org/10.64898/2026.11.16.767062).
