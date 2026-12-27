---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
- paper/scrna-seq
---

# How many donors does a single-cell perturbation study need? Guaranteed bounds on responding cell proportions

## 기본 정보

- Citation key: `wengBoundCellDonorPerturbation2026`
- Item type: preprint
- Authors: G. Weng, Y. Zhao, G.-H. Nam, J. J. Li, P. C. Martin, K. J. Won
- Source: bioRxiv v1, 2026-12-23
- Original: [10.64898/2026.12.20.775644](https://doi.org/10.64898/2026.12.20.775644)
- 주 카테고리: `scRNA-seq`
- 확인 자료: bioRxiv 초록

## 1. 한 줄 요약

같은 공여자의 처리군과 대조군을 비교해 반응 세포 비율의 통계적 하한을 추정한다.

## 2. 연구 질문

처리 전후 같은 세포를 측정할 수 없는 상황에서 반응 세포의 최소 비율을 얼마나 확실히 주장할 수 있는가?

## 3. 데이터와 방법

BoundCell은 처리군과 대조군의 주변분포로부터 얻는 날카로운 하한을 공여자 수준 순차 검정과 결합한다. 공개 paired perturbation 자료, 시뮬레이션 및 대조 세포 무작위 분할로 평가했다.

## 4. 핵심 결과

총 세포 수를 고정했을 때, 공여자당 세포 수를 늘리는 설계보다 공여자 수를 늘리는 설계에서 더 높은 하한을 얻었다. 효과가 없는 대조군 분할에서 저자가 보고한 위양성률은 0.006%였고, 비교한 임계값 기반 방법에서는 최대 95%였다.

## 5. 한계

이 결과는 공여자 내 처리군·대조군을 확보한 설계에 해당한다. 얻는 값은 최소 보장 비율이며, 효과가 작을수록 이를 검출하는 데 더 많은 공여자가 필요했다.

## 6. 재현 또는 활용 포인트

전체 세포 수를 맞춘 조건에서 공여자 수와 공여자당 깊이를 바꾸고, 무처리 분할을 음성 대조로 포함해 하한과 오탐률을 보고한다.

## 7. Transcriptomics·신장이식 연구와의 연결

공여자별 이식 조직 또는 면역세포를 나눠 ex vivo 반응을 측정할 때 공여자 수를 정하고, 희귀 면역 상태의 반응 비율에 하한을 제시하는 데 참고할 수 있다.
