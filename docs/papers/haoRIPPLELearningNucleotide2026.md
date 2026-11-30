---
type: paper
status: reference
rag_priority: medium
updated: '2026-11-30'
tags:
- wiki/paper
---

# RIPPLE: Learning Nucleotide Relations in an RNA Foundation Model

## 기본 정보

- Citation key: `haoRIPPLELearningNucleotide2026`
- Item type: preprint
- Authors: Yushi Hao; Xiaotong Guo; Zicong Ran; Yizhao Yang; Chen Zhao; Lachlan J. M. Coin; Christopher J. Sweeney; Fan Li
- Source: bioRxiv v1, posted 2026-11-26
- Original: [DOI 10.64898/2026.11.23.768763](https://doi.org/10.64898/2026.11.23.768763)
- 주 카테고리: `Bio AI`

## 1. 한 줄 요약

RIPPLE은 외부 구조 입력 없이 sequence만으로 예측에 유용한 희소 nucleotide 관계를 직접 학습하도록 pairwise utility supervision을 넣은 RNA foundation model이다.

## 2. 연구 질문

개별 nucleotide 복원이나 추론 시 구조 입력에 의존하지 않고, 멀리 떨어진 nucleotide 사이의 기능적 관계를 RNA sequence representation에 담을 수 있는가?

## 3. 데이터와 방법

32.4 million RNA sequence로 사전학습하며, nucleotide pair의 predictive utility를 학습 신호로 사용한다. 추론 시에는 sequence만 필요하다. RNA family classification, ribosome loading, secondary structure, 3D contact, splice-site recognition의 다섯 downstream task에서 representation을 평가했다.

## 4. 핵심 결과

- 다섯 downstream task의 전체 성능을 기존 비교군보다 개선했다고 보고했다.
- Utility-guided learning이 informative nucleotide interaction 회수와 representation transfer를 함께 개선했다.
- 구조 정보를 학습 보조 신호로 쓰되 inference input으로 요구하지 않는 설계를 제시했다.

## 5. 한계

Preprint이며 task별 성능 향상의 크기와 데이터 중복 가능성은 전체 benchmark 설정에 의존한다. Patient transcriptome, cell state, disease-specific isoform에 대한 임상적 유용성은 직접 평가하지 않았다.

## 6. 재현 또는 활용 포인트

Pretraining sequence와 downstream test의 family·homology overlap을 차단하고, sequence-only LM 및 명시적 구조 입력 모델과 비교한다. Relation recovery와 downstream score를 함께 보되 splice·contact task는 family-held-out split을 우선한다.

## 7. Transcriptomics·신장이식 연구와의 연결

Rejection 관련 splice site, RNA structure, isoform sequence를 gene-level abundance 밖에서 해석하는 representation 후보가 될 수 있다. Biopsy RNA-seq에서는 sequence score가 실제 differential splicing·long-read isoform evidence를 추가로 설명하는지 확인해야 한다.

## 8. 관련 키워드

- RNA foundation model
- nucleotide relation
- sequence representation
- RNA structure

## 9. Bibliography

Hao, Yushi, et al. “RIPPLE: Learning Nucleotide Relations in an RNA Foundation Model.” _bioRxiv_, 2026. [https://doi.org/10.64898/2026.11.23.768763](https://doi.org/10.64898/2026.11.23.768763).
