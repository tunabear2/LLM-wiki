---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-13'
tags:
- wiki/paper
- paper/microarray
- paper/bulk-rna-seq
- paper/transcriptomics-platform
---

# Evaluating batch correction methods for cross-platform integration of microarray and bulk RNA-seq data

## 기본 정보

- Citation key: `sunEvaluatingMicroarrayRNASeqBatch2026`
- Item type: journal article
- Authors: Xuejun Sun, Yu Zhang, Chuwen Liu, Xiaojing Zheng, Fei Zou
- Source: Briefings in Bioinformatics 27(6), bbag677. 온라인 출판·PubMed 색인 2026-12-10
- Original: [10.1093/bib/bbag677](https://doi.org/10.1093/bib/bbag677)
- PMID: [43165568](https://pubmed.ncbi.nlm.nih.gov/43165568/)
- 주 카테고리: `Microarray`
- 관련 카테고리: `Bulk RNA-seq`, `Transcriptomics / Platform`

## 1. 한 줄 요약

동일 표본의 array·RNA-seq 데이터를 사용해 보정법 13개의 분포 정렬, 군집화, 교차 플랫폼 예측, 차등발현 성능을 비교했다.

## 2. 연구 질문

Microarray와 bulk RNA-seq를 합칠 때 어떤 보정이 플랫폼 차이를 줄이면서 phenotype 신호와 통계적 타당성을 보존하는가?

## 3. 데이터와 방법

4개 paired 실측 데이터셋과 simulation에서 표본별 비지도, 유전자별 비지도, 지도 보정을 비교했다. METSIM과 TCGA-LUSC의 교차 플랫폼 예측에서는 두 플랫폼에 동일인이 있더라도 환자 단위로 학습과 평가를 분리했다. DE에서는 pooled 분석과 연구별 P값을 결합하는 meta-analysis도 비교했다.

## 4. 핵심 결과

- 지도 보정은 정렬과 군집화가 개선돼 보였지만 outcome 정보 누수와 제1종 오류 증가가 나타났다.
- 유전자별 비지도 보정과 연구별 meta-analysis는 DE에서 대체로 오류율을 잘 통제했다. 평가한 예측에서는 ComBat의 종합 성능이 좋았으며, quantile normalization은 기존 표본을 재보정하지 않고 새 표본을 처리할 수 있었다.

## 5. 한계

실측 교차 플랫폼 예측은 METSIM과 TCGA-LUSC에서 평가했다. 군 불균형은 DE 결과에 영향을 줬으므로 보정법의 순위는 phenotype과 데이터 구성에 맞춰 재평가해야 한다.

## 6. 재현 또는 활용 포인트

환자 중복과 cohort provenance를 먼저 점검한다. DE에서는 비지도 유전자별 보정과 연구별 meta-analysis를 동일한 null과 비교한다. 예측에는 신규 표본 처리를 재현한 검증을 추가한다.

## 7. Transcriptomics·신장이식 연구와의 연결

기존 allograft microarray cohort와 새 bulk RNA-seq cohort를 연결할 때 직접 참고할 benchmark다. 센터별 label 비율과 환자 중복을 확인하고, 외부 플랫폼에서 rejection 신호 보존과 예측 calibration을 각각 평가할 수 있다.
