---
type: paper
status: reference
rag_priority: medium
updated: '2026-11-30'
tags:
- wiki/paper
---

# Cell-Type-Specific Expression Is Hard to Predict from Bulk, but It Is Still Useful

## 기본 정보

- Citation key: `navehCellTypeSpecificExpression2026`
- Item type: workshop preprint
- Authors: Gadi Naveh; Amit Miller; Gal Keinan
- Source: arXiv v1, posted 2026-11-25; NeurIPS 2026 AI4DD workshop
- Original: [arXiv:2611.34166](https://arxiv.org/abs/2611.34166)
- 주 카테고리: `Bulk RNA-seq`

## 1. 한 줄 요약

Bulk RNA-seq에서 cell-type proportion보다 cell-type-specific expression(CTSE)이 왜 더 어려운지 선형 추정의 정확도 상한으로 설명하고, 낮은 추정 가능성에도 CTSE가 암 생존 예측에 해석 가능한 신호를 줄 수 있음을 보였다.

## 2. 연구 질문

Single-cell-informed bulk deconvolution에서 CTSE가 proportion보다 어려운 이유는 무엇이며, 어렵게 추정된 CTSE도 임상 outcome 예측에 실용적 가치가 있는가?

## 3. 데이터와 방법

Gene별 CTSE 선형 추정기의 closed-form R² ceiling과, 여러 gene의 증거를 모으는 proportion 추정기의 최적 선형 R² 및 computable lower bound를 유도했다. 사후적으로 learnability가 높은 106개 `(cell type, gene)` pair를 대상으로 targeted deconvolution을 수행하고 non-small-cell lung cancer overall survival을 sparse model로 예측했다.

## 4. 핵심 결과

- CTSE와 proportion 추정 난이도의 차이를 accuracy bound로 설명했다.
- 106개 target에서 추정 난이도는 prognostic value와 일치하지 않았다.
- 대부분 CTSE로 구성된 sparse survival model이 bulk-gene model과 비슷한 예측력을 보였고, 일부 CTSE는 같은 gene의 bulk signal에서 보이지 않던 prognostic association을 드러냈다.

## 5. 한계

Workshop preprint이며 target 106개가 사후적으로 높은 learnability를 가진 집합이었다. NSCLC survival 한 사례에서의 결과이므로 모든 tissue, reference atlas, clinical endpoint에 일반화할 수 없다.

## 6. 재현 또는 활용 포인트

Reference와 bulk cohort를 donor·study 단위로 분리하고, proportion·CTSE·bulk-gene·clinical-only 모델을 같은 split에서 비교한다. CTSE별 이론적 ceiling, 실제 recovery, outcome 순증분, cell-fraction truth와의 일치를 별도로 기록한다.

## 7. Transcriptomics·신장이식 연구와의 연결

Kidney atlas로 bulk allograft biopsy의 immune·tubular CTSE를 복원할 때 무엇이 원천적으로 추정 가능한지 사전 평가하는 기준이다. Graft outcome 모델에서는 bulk-only와 임상 baseline 위의 순증분을 center-held-out cohort에서 확인해야 한다.

## 8. 관련 키워드

- bulk RNA-seq deconvolution
- cell-type-specific expression
- learnability bound
- survival prediction

## 9. Bibliography

Naveh, Gadi, Amit Miller, and Gal Keinan. “Cell-Type-Specific Expression Is Hard to Predict from Bulk, but It Is Still Useful.” _arXiv_, 2026. [https://arxiv.org/abs/2611.34166](https://arxiv.org/abs/2611.34166).
