---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-13'
tags:
- wiki/paper
- paper/bio-ai
- paper/dna-seq-variant-analysis
---

# RNAProfile-Q: an RNA foundation model for post-transcriptional regulation

## 기본 정보

- Citation key: `dingRNAProfileQ2026`
- Item type: preprint
- Authors: K. Ding, L. Liu, B. Parker, J. Wen
- Source: bioRxiv preprint v1, 2026-12-11
- Original: [10.64898/2026.12.09.772736](https://doi.org/10.64898/2026.12.09.772736)
- 주 카테고리: `Bio AI`
- 관련 카테고리: `DNA-seq / Variant Analysis`

## 1. 한 줄 요약

RNA 서열의 공유 표현과 실험 맥락을 분리해 여러 전사 후 조절 readout을 염기 단위로 예측한다.

## 2. 연구 질문

세포와 assay 정보를 조합한 조건을 사용하면, 여러 조절 readout을 공동 학습하고 관측되지 않은 조건 조합에 전이할 수 있는가?

## 3. 데이터와 방법

공유 encoder는 RNA 서열을 읽고, 단백질·세포·assay 조건을 조합한 query는 decoder에 입력한다. 단백질 결합, 구조, 변형, polyadenylation, splicing, translation을 평가하고, 일부 단백질–세포 조합을 학습에서 제외한 뒤 결합 예측을 비교했다.

## 4. 핵심 결과

- Polyadenylation과 m6A 예측에서 비교한 전문 모델보다 좋은 결과를, splice-site 예측에서 SpliceAI와 비슷한 결과를 보고했다.
- 6개 유전자의 splice-disrupting variant 순위화에서 기능 학습 전후 평균 AUROC가 0.530에서 0.837로 올랐다. 보류한 단백질–세포 조합에서는 해당 세포의 query가 같은 단백질의 다른 세포 query보다 나았다.

## 5. 한계

변이 평가가 6개 유전자에 한정된다. 보류한 조합의 결과는 해당 assay·조건 범위에서 얻었으며, kidney allograft나 임상 변이 판정으로의 전이는 평가 범위 밖이다.

## 6. 재현 또는 활용 포인트

유전자 단위로 학습과 평가를 분리하고, 같은 서열에서 올바른 assay 조건과 교환한 조건을 비교한다. Splice-site 정확도와 변이에 따른 splicing 변화 순위는 각각 평가한다.

## 7. Transcriptomics·신장이식 연구와의 연결

이식 biopsy에서 관찰한 splice junction·isoform 차이를 해석하는 보조 근거로 사용할 수 있다. 우선순위가 높은 변이는 환자 RNA의 junction coverage나 독립 long-read 자료와 대조한다.
