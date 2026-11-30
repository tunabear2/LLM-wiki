---
type: paper
status: reference
rag_priority: medium
updated: '2026-11-30'
tags:
- wiki/paper
---

# Robust Single-Cell Analysis through Individual Subsampling

## 기본 정보

- Citation key: `rahmaniRobustSingleCell2026`
- Item type: preprint
- Authors: Elior Rahmani; Sarah Alber; Shlomit Reich-Zeliger; Maximilian Mark; Olatz Etxezarreta Arrastoa; Christina Ergen; Anna Wagner; Emily Benuck; Omer Avram; Yun S. Song; Francisco J. Quintana; Ana C. Anderson; Tsvetelina Chavdarova; Michael I. Jordan; Yue Wang; Nir Yosef
- Source: bioRxiv v1, posted 2026-11-27
- Original: [DOI 10.64898/2026.11.25.769365](https://doi.org/10.64898/2026.11.25.769365); [code](https://github.com/robust-precision-medicine)
- 주 카테고리: `scRNA-seq`

## 1. 한 줄 요약

개인을 반복 subsampling해 어떤 참가자 구성에서도 유지되는 신호만 찾는 framework가 복잡한 모델보다 single-cell differential expression·composition·representation의 cross-cohort 재현성을 높였다고 보고한 연구다.

## 2. 연구 질문

조건과 함께 움직이는 측정되지 않은 개인 특성 때문에 single-cell 결과가 cohort마다 바뀌는 문제를, 더 복잡한 분포 가정 대신 분석 설계로 줄일 수 있는가?

## 3. 데이터와 방법

개인을 subsampling해 condition 관련 pattern의 안정성을 평가하는 공통 framework 안에 differential expression t-test, differential composition chi-squared test, contrastive representation의 linear projection을 구현했다. Cross-cohort replicability를 기존 방법과 비교하고 human blood naive CD4 T cell의 age-associated state를 찾은 뒤 mouse 보존성과 stimulation·CTLA4 blocking 반응을 검증했다.

## 4. 핵심 결과

- 세 분석 유형에서 subsampling 기반 단순 방법이 비교한 최신 방법보다 cross-cohort 재현성이 높았다고 보고했다.
- Naive CD4 T cell에서 11개 반복 가능한 age-associated subpopulation을 찾았다.
- CTLA4-high naive phenotype의 증식 저하와 CTLA4 blocking 뒤 activation program 회복을 실험적으로 확인했다.

## 5. 한계

주요 생물학적 실증은 aging immune cohort에 집중되며, 작은 cohort에서는 반복 subsampling이 검정력을 낮출 수 있다. 모든 platform·batch·질병 confounding 구조를 자동으로 제거하는 방법은 아니다.

## 6. 재현 또는 활용 포인트

Cell이 아니라 donor를 subsampling 단위로 두고, 발견 빈도와 effect-size 분포를 기록한다. Donor-held-out·cohort-held-out 재현성과 donor 수에 따른 power를 보고, pseudobulk baseline 및 mixed model과 비교한다.

## 7. Transcriptomics·신장이식 연구와의 연결

소수 환자의 많은 cell이 만드는 pseudoreplication을 피하면서 rejection-associated immune·tubular state가 환자 구성에 의존하지 않는지 점검할 수 있다. Center·treatment·infection을 층화한 subsampling으로 재현성과 검정력의 균형을 확인해야 한다.

## 8. 관련 키워드

- single-cell reproducibility
- donor subsampling
- differential expression
- cross-cohort validation

## 9. Bibliography

Rahmani, Elior, et al. “Robust Single-Cell Analysis through Subsampling Reveals Hidden Naive T Cell States in Aging.” _bioRxiv_, 2026. [https://doi.org/10.64898/2026.11.25.769365](https://doi.org/10.64898/2026.11.25.769365).
