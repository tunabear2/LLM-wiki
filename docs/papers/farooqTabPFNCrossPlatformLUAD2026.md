---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-20'
tags:
- wiki/paper
- paper/microarray
- paper/cancer-transcriptomics
- paper/bulk-rna-seq
- paper/transcriptomics-platform
---

# TabPFN-Based Cross-Platform Transcriptomic Classification and Candidate Biomarker Prioritization in Lung Adenocarcinoma

## 기본 정보

- Citation key: `farooqTabPFNCrossPlatformLUAD2026`
- Item type: journalArticle
- Authors: A. Farooq, Y. Zhang, M. Rizwan 외
- Source: Interdisciplinary Sciences: Computational Life Sciences, 2026-12-16
- Original: [10.1007/s12539-026-00896-7](https://doi.org/10.1007/s12539-026-00896-7)
- 주 카테고리: `Microarray`
- 관련 카테고리: `Cancer Transcriptomics / Clinical Prediction`, `Bulk RNA-seq`, `Transcriptomics / Platform`
- 확인 자료: 출판사·PubMed 공식 초록 및 공개 데이터 목록, PMID 43197155

## 1. 한 줄 요약

Microarray에서 학습한 폐선암 분류를 RNA-seq 코호트에 이전해 순위 판별력과 고정 임계값 성능을 비교했다.

## 2. 연구 질문

GEO microarray에서 학습한 분류기와 결정 임계값을 독립 TCGA RNA-seq로 옮길 때 얼마나 유지되는가?

## 3. 데이터와 방법

GSE19188, GSE75037, GSE10072의 공통 5,484개 유전자를 ComBat으로 조화했다. 층화 분할의 GEO 학습 파티션에서 분산과 ANOVA로 100개 유전자를 골랐다. TabPFN과 CatBoost, XGBoost, Random Forest를 비교하고 TCGA-LUAD RNA-seq는 외부 평가에만 사용했다.

## 4. 핵심 결과

비교 모델의 ROC-AUC는 모두 0.998 이상이었다. 외부 TCGA에서 TabPFN의 정확도는 98.5%, MCC는 0.924였다. 저자들은 비슷한 ROC-AUC와 다른 MCC를 GEO에서 정한 임계값의 전이 성능 차이로 해석했다.

## 5. 한계

외부 평가는 TCGA-LUAD 한 코호트의 종양·정상 구분에 한정된다. 가용 초록에서는 분할과 ComBat 적합의 세부 순서에 관한 정보가 제한적이다. 후보 유전자의 생존 분석은 탐색적 단변량 결과다.

## 6. 재현 또는 활용 포인트

GEO ID와 TCGA-LUAD로 재현할 때 보정 적합, 유전자 선택, 임계값 결정을 학습 폴드 안에서 수행하고 외부에서 AUROC, MCC 및 보정을 함께 본다.

## 7. Transcriptomics·신장이식 연구와의 연결

기존 이식 생검 microarray에서 새 RNA-seq로 rejection 모델을 옮길 때, 새 플랫폼의 순위 성능이 유지되는지와 동일 임계값이 적절한지를 각각 확인할 수 있다.
