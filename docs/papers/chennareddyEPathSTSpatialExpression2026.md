---
type: paper
status: reference
rag_priority: medium
updated: '2027-01-02'
tags:
- wiki/paper
---

# Efficient Histopathology Representation Learning for Spatial Gene Expression Prediction

## 기본 정보

- Citation key: `chennareddyEPathSTSpatialExpression2026`
- Item type: preprint
- Authors: S. Chennareddy, A. Yurovsky
- Source/date: arXiv v1, submitted 2026-12-02; listed 2026-12-29
- Original: [10.48550/arXiv.2612.43776](https://doi.org/10.48550/arXiv.2612.43776)
- URL: [원문](https://arxiv.org/abs/2612.43776v1)

## 1. 한 줄 요약

ePathST는 병리 기반모델을 작은 모델로 증류해 H&E에서 여러 공간 범위의 조직 맥락을 반영한 유전자 발현을 추정한다.

## 2. 데이터·방법과 결과

유방암·대장암·신장암 절편에서 H-Optimus-0의 표현을 소형 ConvNeXt에 증류하고, 공간 그래프를 연결했다. HEST-1K에서 저자가 보고한 평균 Pearson 상관은 0.3687이었다. 외부 신장암 평가가 포함됐으며 신장이식 생검으로의 전이는 추가 검증이 필요한 과제다.

## 3. Transcriptomics·신장이식 연구와의 연결

이식 생검에서 H&E 기반 공간 RNA의 계산 비용과 정확도를 비교할 때 참고할 수 있다. 실제 발현을 측정한 이식 절편에서 염증과 섬유화 신호를 별도로 검증해야 한다.
