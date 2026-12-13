---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-13'
tags:
- wiki/paper
- paper/cancer-transcriptomics
- paper/bulk-rna-seq
---

# Prioritizing patients by baseline gene expression across diseases: Promise and limitations

## 기본 정보

- Citation key: `skolnickPrioritizingPatientsBaseline2026`
- Item type: preprint
- Authors: J. Skolnick, H. Zhou, B. Srinivasan, B. Benigno
- Source: medRxiv preprint v1, 2026-12-10
- Original: [10.64898/2026.12.09.26370075](https://doi.org/10.64898/2026.12.09.26370075)
- 주 카테고리: `Cancer Transcriptomics / Clinical Prediction`
- 관련 카테고리: `Bulk RNA-seq`

## 1. 한 줄 요약

치료 전 발현으로 환자를 순위화했을 때 임상 outcome이 순위의 양끝에 얼마나 농축되는지 39개 공개 데이터셋에서 평가했다.

## 2. 연구 질문

Baseline RNA가 치료 반응 가능성이 높거나 낮은 환자를 가려내는 데 임상변수 위의 추가 정보를 주는가?

## 3. 데이터와 방법

암, 패혈증, 관상동맥질환, 염증성 질환의 공개 데이터셋에서 baseline RNA로 만든 환자 순위를 outcome을 가린 환자에게 평가했다. 치료·예후·진단 과제에서 순위의 양끝을 살펴보고, 임상변수가 있는 치료 데이터에서는 RNA를 추가한 경우를 비교했다.

## 4. 핵심 결과

- 통합 요약에서 순위 하위 10%의 불리한 outcome 비율은 55%였고 전체는 40%였다. 상위 10%의 유리한 outcome 비율은 72%였고 전체는 61%였다.
- 임상변수가 있는 치료 데이터에서 RNA를 추가하면 양끝의 반응자·비반응자 선별이 개선됐다고 보고했다. 중간 순위에서는 정보가 적었다.

## 5. 한계

질환과 endpoint가 다른 후향적 공개 자료를 합친 결과다. 전체 요약치를 특정 암이나 치료의 효과로 해석하기 어렵고, 실제 치료 선택에 대한 전향적 검증이 필요하다.

## 6. 재현 또는 활용 포인트

환자 및 외부 코호트를 분리해 clinical-only와 clinical+RNA를 비교한다. 상·하위 구간의 환자 수, 절대 사건율, calibration을 함께 보고한다.

## 7. Transcriptomics·신장이식 연구와의 연결

이식 전후 RNA를 graft outcome의 임상 baseline에 추가할 때, 전체 판별 지표와 별도로 고위험 구간의 사건율과 중간 구간의 불확실성을 정량화하는 설계에 참고할 수 있다.
