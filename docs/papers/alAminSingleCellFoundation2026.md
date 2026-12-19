---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-19'
tags:
- wiki/paper
---

# Cross-species single-cell foundation models identify ribosomal signatures of aging conserved between invertebrates and mammals

## 기본 정보

- Citation key: `alAminSingleCellFoundation2026`
- Item type: preprint
- Authors: Mohammad Aman Ullah Al Amin; Khoi Le; Hong Qin
- DOI: 10.64898/2026.07.24.740647
- PMID: 42619888
- URL: [bioRxiv v3](https://www.biorxiv.org/content/10.64898/2026.07.24.740647v3)
- Source/date: bioRxiv revised v3, 2026-12-10 (이전 제목의 PubMed 등재 2026-08-20)

## 1. 한 줄 요약

scGPT와 Geneformer를 네 종의 단일세포 자료로 미세조정해 연령을 분류하고, 두 모델에서 공통으로 높은 순위의 리보솜 단백질 유전자들을 확인했다.

## 2. 왜 중요한가

v3에서는 네 종이 공유하는 2,337개 직교 유전자를 사용했다. 두 모델 모두 RPS27을 연령 예측 기여도 1위로 평가했고, 리보솜 단백질 유전자를 가렸을 때 임의의 유전자를 같은 수만큼 가린 경우보다 정확도가 크게 하락했다. 보고된 정확도는 세포 단위 분할에서 얻었다.

## 3. 내 연구에 연결할 점

Recipient/donor age가 rejection embedding을 교란할 수 있으므로 age-stratified donor holdout을 두고, scGPT와 Geneformer가 공통으로 지지하는 gene program과 model-specific attribution을 구분해야 한다.

## 4. Bibliography

Al Amin, Mohammad Aman Ullah, Khoi Le, and Hong Qin. "Cross-species single-cell foundation models identify ribosomal signatures of aging conserved between invertebrates and mammals." _bioRxiv_, 2026. [https://doi.org/10.64898/2026.07.24.740647](https://doi.org/10.64898/2026.07.24.740647).
