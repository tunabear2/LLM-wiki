---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
- paper/cancer-transcriptomics
- paper/bio-ai
- paper/bulk-rna-seq
- paper/microarray
---

# Robust cancer outcome prediction across tumor types with bulk gene expression embeddings

## 기본 정보

- Citation key: `iranpourFoundationDXCancerOutcomes2026`
- Item type: preprint
- Authors: A. Iranpour, C. M. Garcia Fernandez, L. de Groot, D. Stoker, J. Ubels, J. de Ridder
- Source: medRxiv v1, 2026-12-22
- Original: [10.64898/2026.12.22.26371247](https://doi.org/10.64898/2026.12.22.26371247)
- 주 카테고리: `Cancer Transcriptomics / Clinical Prediction`
- 관련 카테고리: `Bio AI`, `Bulk RNA-seq`, `Microarray`
- 확인 자료: medRxiv 본문, 초록 및 데이터·코드 공개문

## 1. 한 줄 요약

FoundationDX는 유전자별 임베딩을 유지하는 저랭크 판독부로 bulk 발현 예후 모델을 다른 코호트와 플랫폼에 적용했다.

## 2. 연구 질문

유전자별 정보를 유지하면 평균 풀링에 비해 신규 기관과 발현 측정 플랫폼으로의 전이가 개선되는가?

## 3. 데이터와 방법

ARCHS4의 암 관련 bulk 발현 약 2.3만 건으로 Set Transformer를 사전학습했다. 인코더를 고정하고 유전자 토큰에 저랭크 이중선형 판독부를 학습했다. TCGA 암종에서 penalized Cox와 같은 임베딩의 평균 풀링 등을 비교하고, 유방암 모델을 microarray 기반 METABRIC 및 RNA-seq 기반 SCAN-B에 적용했다.

## 4. 핵심 결과

여러 외부 암 코호트에서 예후 분리가 유지됐고, 유방암에서는 동일한 모델을 두 외부 플랫폼에 적용해 생존 차이를 보고했다. 판독부를 분해해 개별 유전자와 해당 유전자의 전사체 맥락이 점수에 기여하는 부분을 살펴봤다.

## 5. 한계

후향적 프리프린트다. 플랫폼 이동은 코호트·시기 차이와 함께 일어났다. 임상변수 대비 추가 가치가 암종마다 달랐고 점수를 사용한 의사결정의 효과는 평가하지 않았다.

## 6. 재현 또는 활용 포인트

[공개 모델과 분석 스크립트](https://github.com/deRidderLab/FoundationDX)로 인코더, 전처리 통계, 판독부를 고정한 뒤 외부 코호트의 순위 성능과 보정을 별도로 평가한다.

## 7. Transcriptomics·신장이식 연구와의 연결

기존 이식 생검 microarray와 신규 RNA-seq를 독립 검증에 쓰고, 유전자별 판독부의 이식편 소실 예측력을 평균 풀링 및 임상 기준선과 비교할 수 있다.
