---
type: paper
status: reference
rag_priority: medium
updated: '2026-11-30'
tags:
- wiki/paper
---

# PRS-LDmix: Ancestry-Mixed LD Panels for Polygenic Risk Prediction

## 기본 정보

- Citation key: `kooPRSLDmixAncestryMixed2026`
- Item type: preprint
- Authors: Gihoon Koo; Daehyun Lee
- Source: bioRxiv v1, posted 2026-11-26
- Original: [DOI 10.64898/2026.11.24.767901](https://doi.org/10.64898/2026.11.24.767901)
- 주 카테고리: `GWAS`

## 1. 한 줄 요약

PRS-LDmix는 multi-ancestry meta-analysis의 LD가 단일 ancestry panel과 맞지 않는 문제를 해결하기 위해 cohort ancestry 비율로 ancestry-specific LD block을 혼합해 PRS-CS에 공급한다.

## 2. 연구 질문

Ancestry별 summary statistics가 없고 combined GWAS만 있을 때, 실제 cohort의 mixed LD를 더 잘 근사해 diverse·admixed sample의 PRS를 개선할 수 있는가?

## 3. 데이터와 방법

32,953명·29개 population reference에서 ancestry-specific LD panel을 공통 block과 SNP에 맞췄다. Cohort ancestry 비율로 LD를 평균해 PRS-CS의 prior와 sampler는 바꾸지 않고 LD input만 대체했다. European ancestry와 African, East Asian, South Asian ancestry를 섞은 simulated GWAS에서 majority-ancestry panel과 비교했다.

## 4. 핵심 결과

- Mixed panel이 majority-ancestry panel보다 simulated true LD를 더 가깝게 근사했다.
- Ancestry가 균형에 가까워지면 panel 선택에 따른 PRS 차이가 PRS-CS run-to-run variation보다 커졌다.
- 특히 European–African mixture에서 majority panel보다 정확했지만, 항상 다른 단일 ancestry panel보다 우수한 것은 아니었다.

## 5. 한계

주요 검증이 simulation이며 실제 diverse cohort의 임상 outcome과 calibration은 확인되지 않았다. Cohort ancestry 비율 추정과 reference coverage에 의존하고 local ancestry를 직접 모델링하지 않는다.

## 6. 재현 또는 활용 포인트

Ancestry proportion estimation 방법과 LD reference version을 고정한다. Majority·minority·mixed panel을 같은 summary statistics에서 비교하고 ancestry stratum별 R², calibration, tail-risk 분포와 run-to-run variation을 보고한다.

## 7. Transcriptomics·신장이식 연구와의 연결

다양한 donor·recipient ancestry를 가진 cohort에서 graft outcome·신기능 PRS를 만들 때 meta-analysis LD mismatch를 줄이는 후보가 된다. PRS를 biopsy cell-state eQTL·expression과 연결하기 전 ancestry별 calibration과 center-held-out validation이 필요하다.

## 8. 관련 키워드

- polygenic risk score
- linkage disequilibrium
- multi-ancestry GWAS
- admixed population

## 9. Bibliography

Koo, Gihoon, and Daehyun Lee. “PRS-LDmix: Ancestry-Mixed Linkage Disequilibrium Reference Panels for Polygenic Risk Prediction in Diverse and Admixed Cohorts.” _bioRxiv_, 2026. [https://doi.org/10.64898/2026.11.24.767901](https://doi.org/10.64898/2026.11.24.767901).
