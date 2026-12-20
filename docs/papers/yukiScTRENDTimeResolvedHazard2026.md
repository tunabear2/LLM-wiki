---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-20'
tags:
- wiki/paper
- paper/scrna-seq
- paper/cancer-transcriptomics
- paper/bulk-rna-seq
- paper/transcriptomics-platform
---

# scTREND: An annotation-free single-cell time-resolved and condition-dependent hazard model

## 기본 정보

- Citation key: `yukiScTRENDTimeResolvedHazard2026`
- Item type: preprint
- Authors: S. Yuki, C. Mizukoshi, S. Hayashi, K. Abe, T. Shimamura
- Source: bioRxiv preprint v2, 2026-12-14 개정
- Original: [10.64898/2026.01.26.701686](https://doi.org/10.64898/2026.01.26.701686)
- 주 카테고리: `scRNA-seq`
- 관련 카테고리: `Cancer Transcriptomics / Clinical Prediction`, `Bulk RNA-seq`, `Transcriptomics / Platform`
- 확인 자료: bioRxiv 공식 초록

## 1. 한 줄 요약

세포 유형 라벨 없이 single-cell 기준 발현과 bulk·공간 발현을 연결해 세포 상태별 위험 연관을 시간대와 임상 조건별로 추정한다.

## 2. 연구 질문

세포 상태와 예후의 연관이 추적 시기나 임상·유전 조건에 따라 달라질 때, 제한된 single-cell outcome 자료로 이를 평가할 수 있는가?

## 3. 데이터와 방법

단일세포 임베딩으로 bulk 또는 공간 발현을 deconvolution하고, 구간별 상수 위험 모형으로 시간과 조건에 따른 세포 수준 계수를 추정했다. 시뮬레이션과 흑색종·투명세포 신세포암 등 사례에 적용했다.

## 4. 핵심 결과

- 시뮬레이션에서 시간·조건별 계수 패턴을 복원했고, 대다수 조건에서 기존 비교 방법보다 예측 성능이 높았다. Reference 세포를 줄인 평가에서도 예측 성능이 유지됐다.
- 투명세포 신세포암에서 증식 중인 CD8 T 세포 상태의 풍부도는 BAP1 변이 조건에서 모형이 추정한 위험과 더 강한 양의 연관을 보였다.

## 5. 한계

세포 수준 계수는 기준 세포 구성, deconvolution 및 시간 구간 설정에 의존한다. 개별 세포의 직접 관찰 위험이나 인과 효과는 이 분석에서 확인할 수 없다.

## 6. 재현 또는 활용 포인트

공개 [scTREND 코드](https://github.com/R301Carbine/scTREND)로 분석을 재현하고, 시간대별 사건 수와 고정계수 Cox 기준모형 대비 성능을 보고한다.

## 7. Transcriptomics·신장이식 연구와의 연결

이식 후 초기·후기의 생검 세포 상태가 graft failure와 다르게 연관되는지 평가할 수 있다. 여러 생검이 있는 경우 환자 단위로 분리하고, 생검 시점 이후의 예후를 정의한다.
