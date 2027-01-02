---
type: paper
status: reference
rag_priority: medium
updated: '2027-01-02'
tags:
- wiki/paper
---

# SHIFT: Variance-aware Flow Transport in Gene Space for Single-Cell Perturbation Response Prediction

## 기본 정보

- Citation key: `guoSHIFTSingleCellFlowTransport2026`
- Item type: preprint
- Authors: Y. Guo, H. Zhang, J. Wang, B. Hu, C. Ye, Y. Yang, Q. Yang, X. Zhang
- Source/date: arXiv v1, submitted 2026-12-23; listed 2026-12-31
- Original: [10.48550/arXiv.2612.47357](https://doi.org/10.48550/arXiv.2612.47357)
- URL: [원문](https://arxiv.org/abs/2612.47357v1)

## 1. 한 줄 요약

SHIFT는 유전자 발현 공간에서 세포 분포를 이동시키며 자극 간 평균 반응 차이와 유전자별 영값 비율을 함께 모델링한다.

## 2. 데이터·방법과 결과

발현 변화 손실을 추가한 flow matching과 영값·유전자별 분산을 위한 디코더를 사용했다. 유전적·약물·사이토카인 섭동 자료를 평가했고, 저자들은 Tahoe와 IREA의 보류 조건에서 차등발현 유전자 회복이 비교 방법보다 높았다고 보고했다.

## 3. Transcriptomics·신장이식 연구와의 연결

이식 면역세포의 자극 반응을 평가할 때 평균 변화뿐 아니라 발현 세포 비율, 환자별 분산과 자극 간 예측 구별을 함께 확인할 수 있다.
