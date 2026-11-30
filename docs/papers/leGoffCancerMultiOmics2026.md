---
type: paper
status: reference
rag_priority: medium
updated: '2026-11-30'
tags:
- wiki/paper
---

# Cancer Multi-Omics Joint Dimension Reduction for Survival Prediction

## 기본 정보

- Citation key: `leGoffCancerMultiOmics2026`
- Item type: preprint
- Authors: Vincent Le Goff; Vincent Guillemot; Cathy Philippe; Wiam Ahdidou; Gwendoline Mendes; Jean-François Deleuze; Edith Le Floch; Arnaud Gloaguen
- Source: arXiv v1, posted 2026-11-24
- Original: [arXiv:2611.32382](https://arxiv.org/abs/2611.32382); [code](https://github.com/vlegoff/MultiOBenchmark)
- 주 카테고리: `Cancer Transcriptomics / Clinical Prediction`

## 1. 한 줄 요약

18개 TCGA 암종에서 12개 multi-omics joint dimension-reduction 방법을 같은 survival pipeline으로 비교해, clinical covariate와 결합할 때의 예측력과 prognostic marker 안정성을 평가한 benchmark다.

## 2. 연구 질문

고차원 multi-omics를 낮은 차원의 latent space로 줄이는 방법이 암 생존 예측과 해석 가능한 biomarker 발굴에 일관된 이득을 주는가?

## 3. 데이터와 방법

18개 TCGA cancer dataset에서 12개 joint dimension-reduction(JDR) 방법을 비교했다. Latent representation을 만든 뒤 clinical data 포함·미포함 survival model을 학습했고, 네 방법에는 새 환자의 latent score를 계산하는 out-of-sample 기능을 추가했다. Bootstrap으로 암종 간 prognostic marker 안정성을 평가하고 low-grade glioma에서 해석 사례를 제시했다.

## 4. 핵심 결과

- JDR representation은 clinical data와 결합할 때 생존 예측을 개선할 수 있었지만 암종별 변이가 컸다.
- JIVE와 RGCCA가 비교한 JDR 방법 중 상대적으로 우수했다.
- JDR만으로는 clinical-only 성능과 비슷한 수준이었고, bootstrap에서 반복적으로 선택되는 marker를 제시했다.

## 5. 한계

TCGA retrospective cohort 중심이며 암종 간 결과 편차가 컸다. 독립 병원·치료 cohort에서의 external validation과 missing-omics 상황은 초록에서 확인되지 않아 임상 배포 성능으로 해석할 수 없다.

## 6. 재현 또는 활용 포인트

Patient-level split 안에서 dimension reduction, feature selection, survival fitting을 모두 수행한다. Clinical-only·single-omics·early-concatenation baseline과 C-index뿐 아니라 calibration, time-dependent AUC, bootstrap selection stability를 함께 비교한다.

## 7. Transcriptomics·신장이식 연구와의 연결

Biopsy transcriptomics, donor/recipient genotype, clinical covariate를 graft survival이나 rejection-free survival에 결합할 때 JDR benchmark 구조를 옮길 수 있다. Center-held-out validation에서 clinical-only 대비 순증분과 marker 안정성을 먼저 확인해야 한다.

## 8. 관련 키워드

- cancer multi-omics
- survival prediction
- joint dimension reduction
- biomarker stability

## 9. Bibliography

Le Goff, Vincent, et al. “Cancer Multi-Omics Joint Dimension Reduction Leads to Reliable and Interpretable Survival Predictions.” _arXiv_, 2026. [https://arxiv.org/abs/2611.32382](https://arxiv.org/abs/2611.32382).
