---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-20'
tags:
- wiki/paper
- paper/bulk-rna-seq
- paper/transcriptomics-platform
---

# GLASS: a graph learning algorithm for screening splice-aware alignments of long-read RNA-seq data

## 기본 정보

- Citation key: `liGLASSSpliceAwareReadFiltering2026`
- Item type: journalArticle
- Authors: J. Li, Z. Tan, G. Li, T. Yu
- Source: BMC Genomics, 2026-09-30 온라인 출판, 2026-12-18 출판사 최종본, 2026-12-19 PubMed 등재
- Original: [10.1186/s12864-026-13334-1](https://doi.org/10.1186/s12864-026-13334-1)
- 주 카테고리: `Bulk RNA-seq`
- 관련 카테고리: `Transcriptomics / Platform`
- 확인 자료: BMC Genomics 본문 및 PubMed, PMID 43212466

## 1. 한 줄 요약

Long-read RNA-seq 정렬 후 splice pattern을 검사해 보수적인 전사체 조립의 정밀도를 높이는 그래프 기반 필터다.

## 2. 연구 질문

Read와 alternative splicing 이벤트의 연결을 이용하면 splice-aware 정렬의 의심 신호를 걸러 전사체 조립 정밀도를 높일 수 있는가?

## 3. 데이터와 방법

Read–AS 이벤트 이분 그래프와 BipartiteGCN으로 annotation과 불일치하거나 신뢰도가 낮은 read를 식별했다. 여러 데이터셋·assembler·annotation, minisplice/2passtools 처리 결과 및 PacBio 데이터에서 평가했다.

## 4. 핵심 결과

- 실제 데이터셋 10개에서 spliced read를 평균 2.41% 제거했다.
- 짝지은 short-read 자료에서 GLASS가 보존한 접합 중 16.06%, 제거한 접합 중 1.08%가 정확히 일치했다. 여러 비교에서 조립 정밀도는 높아졌고 민감도는 소폭 낮아졌다.

## 5. 한계

Annotation과 다른 접합에는 실제 미등록 isoform도 포함될 수 있다. 정밀도가 우선인 조립과 새 isoform 탐색에 서로 다른 필터 기준이 필요하다.

## 6. 재현 또는 활용 포인트

동일 정렬에서 필터 전후의 transcript precision·recall과 read 보존량을 비교한다. Annotation 밖 isoform은 독립 read나 다른 기술로 교차 확인한다.

## 7. Transcriptomics·신장이식 연구와의 연결

Allograft biopsy에서 후보 isoform을 정량할 때는 신뢰도 필터를 적용해 보고, 거부반응에 특이적인 새 isoform 후보는 원본 정렬에서도 살펴볼 수 있다.
