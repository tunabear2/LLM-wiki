---
type: paper
status: reference
rag_priority: medium
updated: '2027-01-02'
tags:
- wiki/paper
---

# CytoMemOmics: A Memory-Augmented Virtual Cell Agent for Multi-Omics Cytokine Perturbation Response Prediction

## 기본 정보

- Citation key: `gaoCytoMemOmicsCytokinePerturbation2026`
- Item type: preprint
- Authors: Y. Gao, C. Hu, C. Y.-C. Chen
- Source/date: arXiv v1, 2026-12-31
- Original: [10.48550/arXiv.2612.50396](https://doi.org/10.48550/arXiv.2612.50396)
- URL: [원문](https://arxiv.org/abs/2612.50396v1)

## 1. 한 줄 요약

CytoMemOmics는 신호전달 사전지식과 이전 반응 자료를 결합해 사이토카인 자극 후 RNA·표면 단백질·분비 단백질의 변화를 예측한다.

## 2. 데이터·방법과 결과

다중모달 Transformer에 기전 메모리와 실험 메모리를 결합하고 세 측정 유형의 일곱 데이터셋을 평가했다. Parse10M에서 저자가 보고한 발현 변화 Pearson 상관은 0.862였다. 메모리의 참조 데이터 구성과 평가 공여자의 중복 여부가 전이 성능을 해석하는 데 중요하다.

## 3. Transcriptomics·신장이식 연구와의 연결

거부반응의 사이토카인 활성 상태를 추정할 때 환자 단위로 참조 자료와 평가 자료를 나누고, 전사체 변화와 표면·분비 단백질의 일치도를 각각 측정할 수 있다.
