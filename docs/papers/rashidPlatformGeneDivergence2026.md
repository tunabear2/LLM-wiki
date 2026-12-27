---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
- paper/bulk-rna-seq
- paper/scrna-seq
- paper/cancer-transcriptomics
- paper/transcriptomics-platform
---

# Platform gene divergence: quantifying gene-level differences between bulk and single-cell transcriptomics in breast cancer

## 기본 정보

- Citation key: `rashidPlatformGeneDivergence2026`
- Item type: journalArticle
- Authors: M. M. Rashid, B. H. Low, K. Selvarajoo
- Source: Briefings in Bioinformatics, 2026-12-21
- Original: [10.1093/bib/bbag691](https://doi.org/10.1093/bib/bbag691)
- 주 카테고리: `Bulk RNA-seq`
- 관련 카테고리: `scRNA-seq`, `Cancer Transcriptomics / Clinical Prediction`, `Transcriptomics / Platform`
- 확인 자료: 출판사 논문과 PubMed, PMID 43222540

## 1. 한 줄 요약

PGD는 짝지은 bulk RNA-seq와 단일세포 pseudobulk 사이의 차이가 어느 유전자에 집중되는지 측정하는 지표다.

## 2. 연구 질문

같은 조직에서 bulk와 pseudobulk가 다른 이유를 유전자별로 정량화하고, 플랫폼에 민감한 발현 프로그램을 찾을 수 있는가?

## 3. 데이터와 방법

유방암, 피하지방, 건강한 망막의 짝지은 데이터에 선형 혼합효과 모형을 적용해 유전자별 발현 분산을 분해했다. 차이가 큰 유전자 집합과 나머지 유전자에서 일치도 및 기능 농축을 비교했다.

## 4. 핵심 결과

데이터셋별로 약 15–25%의 유전자가 플랫폼 차이에 민감한 집합으로 분류됐다. 유방암과 지방에서 bulk 쪽은 기질·면역·대사 프로그램의 비중이 높았고 pseudobulk 쪽은 세포 내 조절 프로그램이 두드러졌다.

## 5. 한계

플랫폼 항에는 해리, 세포 포획 및 핵 기반 측정 같은 실험 차이도 들어갈 수 있다. 추정치는 짝지은 검체와 조직 맥락에 의존한다.

## 6. 재현 또는 활용 포인트

[공개 코드](https://github.com/mamun41/PGD-Platform-Gene-Divergence-)에서 환자 ID로 짝을 맞춰 분석한다. 플랫폼에 민감한 유전자의 비율과 예측 모델에 이 유전자를 넣고 뺄 때의 성능을 함께 기록한다.

## 7. Transcriptomics·신장이식 연구와의 연결

같은 이식 신장 생검의 bulk와 single-cell·single-nucleus 발현을 비교해 섬유화 및 면역 관련 서명이 측정 방식에 얼마나 민감한지 확인할 수 있다.
