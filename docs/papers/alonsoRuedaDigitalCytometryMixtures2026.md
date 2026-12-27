---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
- paper/bulk-rna-seq
---

# Digital cytometry across biological use-case scenarios and downstream analyses based on controlled in vitro bulk mixtures

## 기본 정보

- Citation key: `alonsoRuedaDigitalCytometryMixtures2026`
- Item type: journalArticle
- Authors: E. Alonso-Rueda, S. Hermeling, B. Danko, E. Mersdorf-Weber, J. A. Schick 등
- Source: BMC Genomics, 2026-12-17 온라인 출판, 2026-12-20 PubMed 및 2026-12-21 MEDLINE 날짜
- Original: [10.1186/s12864-026-13708-5](https://doi.org/10.1186/s12864-026-13708-5)
- 주 카테고리: `Bulk RNA-seq`
- 확인 자료: 출판사 본문과 PubMed, PMID 43216937

## 1. 한 줄 요약

세포 비율이 알려진 실제 bulk 혼합물을 사용해 세포 조성 추정과 후속 유전자 발현 해석을 함께 비교했다.

## 2. 연구 질문

세포 비율, 세포 유형 간 유사도, 참조 누락 및 교란 신호가 deconvolution과 후속 차등발현에 어떤 영향을 주는가?

## 3. 데이터와 방법

조성이 정해진 in vitro 혼합 bulk RNA-seq 시료 100개를 제작했다. CIBERSORTx, DWLS, BayesPrism, InstaPrism을 비교하고, 세포 유형별 발현을 복원하는 세 방법의 차등발현 및 유전자 집합 결과도 평가했다.

## 4. 핵심 결과

이 혼합물에서 BayesPrism과 InstaPrism은 회귀 기반 비교 방법보다 세포 분율 오차가 작았다. 참조를 구성하는 세포 유형과 혼합물의 발현 차이가 조성 및 발현 복원 결과에 영향을 미쳤다.

## 5. 한계

배양 세포로 만든 혼합물은 실제 생검의 RNA 함량 차이, 조직 처리, 질환 상태를 모두 재현하기 어렵다. 세포 유형별 발현은 그룹 단위로 추정했다.

## 6. 재현 또는 활용 포인트

같은 참조에서 세포 유형 누락, 희귀 세포 비율, 질환 상태 변화의 영향을 각각 조작한다. 조성 오차와 함께 차등발현 방향 및 경로 농축 회수율을 보고한다.

## 7. Transcriptomics·신장이식 연구와의 연결

거부반응 생검에서는 건강한 참조가 포착하지 못하는 손상 세뇨관과 면역 상태가 세포 비율에 주는 영향을 조직학이나 짝지은 단일세포 자료와 대조할 수 있다.
