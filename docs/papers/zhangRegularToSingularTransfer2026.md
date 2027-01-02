---
type: paper
status: reference
rag_priority: medium
updated: '2027-01-02'
tags:
- wiki/paper
---

# Regular-to-Singular Transfer of Statistical Models: Which Statistics Should a Frozen Network Receive?

## 기본 정보

- Citation key: `zhangRegularToSingularTransfer2026`
- Item type: preprint
- Authors: Y. Zhang, S. Zhang, L. W. Wang, C. Ren, W. Xu, X. Zhou, Q. Zhang
- Source/date: arXiv v1, 2026-12-31
- Original: [10.48550/arXiv.2612.50934](https://doi.org/10.48550/arXiv.2612.50934)
- URL: [원문](https://arxiv.org/abs/2612.50934v1)

## 1. 한 줄 요약

원자료 공유 없이 통계 모델의 예측을 압축해 동결 scGPT에 전달하고, 동결 표현이 수용할 수 있는 업데이트의 범위를 측정했다.

## 2. 데이터·방법과 결과

공유한 비표지 입력에서 얻은 예측 요약으로 선형 판독기와 단조 비선형 디코더를 갱신했다. 세 RNA–단백질 코호트에서 적은 요약으로 전체 판독기 갱신 결과를 거의 재현했지만, 그 전체 갱신이 원 모델의 변화 중 포착한 비율은 작았다. 외부 유방암 코호트에서 이전한 생존 모델의 예후 정보도 확인했다.

## 3. Transcriptomics·신장이식 연구와의 연결

이식 기관 간 예측을 이식할 때 요약 압축의 손실과 동결 임베딩 자체의 한계를 분리하고, 임상 변수·발현 기반 판독기를 기준으로 비교할 수 있다.
