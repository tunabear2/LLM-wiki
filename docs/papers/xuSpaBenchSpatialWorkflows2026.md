---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-13'
tags:
- wiki/paper
- paper/transcriptomics-platform
---

# Systematic Benchmarking of Sequencing-based Spatial Transcriptomics Workflows

## 기본 정보

- Citation key: `xuSpaBenchSpatialWorkflows2026`
- Item type: preprint
- Authors: Y. Xu, Y. You, Y. You, W. Ren, S. Lu, X. Liu, L. Tian, Y. Chen, M. E. Ritchie
- Source: bioRxiv preprint v1, 2026-12-08
- Original: [10.64898/2026.12.08.772123](https://doi.org/10.64898/2026.12.08.772123)
- 주 카테고리: `Transcriptomics / Platform`

## 1. 한 줄 요약

Sequencing 기반 spatial transcriptomics에서 normalization, feature selection, clustering을 조합한 전체 workflow의 spatial-domain 성능을 평가했다.

## 2. 연구 질문

Spatial-domain 구분 정확도는 개별 전처리 단계, clustering, 조직 자체의 특성 중 무엇의 영향을 크게 받는가?

## 3. 데이터와 방법

Visium, Visium HD, Slide-seq, Stereo-seq를 포함한 8개 조직 유형의 12개 라벨 자료에서 400개 workflow를 평가했다. 기본 설정의 결과 4,663건과 5만 건이 넘는 parameter trial을 분석했다.

## 4. 핵심 결과

- 기본 설정에서는 표본 특성의 영향이 가장 컸고 다음은 clustering이었다. Normalization과 feature selection의 영향은 비교적 작았다.
- 탐색 후 전체 workflow의 88.6%에서 결과가 개선됐다고 보고했다. SpatialPCA, SpatialLeiden, BANKSY를 포함한 조합은 기본값 대비 개선 폭이 컸다.

## 5. 한계

기존 라벨이 있는 sequencing 플랫폼의 domain 평가다. 영상 기반 assay나 이식 병변에 대한 일반화, 보류한 조직에서의 튜닝 이득은 별도 검증이 필요하다.

## 6. 재현 또는 활용 포인트

공통 공간 domain 라벨과 동일한 평가 지표를 두고 기본 설정과 튜닝 결과를 함께 기록한다. 튜닝에 사용한 section과 최종 평가 section을 분리한다.

## 7. Transcriptomics·신장이식 연구와의 연결

Allograft section의 피질·수질 또는 염증·섬유화 영역을 분리할 때 전처리보다 clustering과 section 차이를 우선 검증하는 근거다. 독립 환자 section에서 병리 영역 일치도를 측정할 수 있다.
