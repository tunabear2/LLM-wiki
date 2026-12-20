---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-20'
tags:
- wiki/paper
- paper/transcriptomics-platform
- paper/bulk-rna-seq
- paper/scrna-seq
- paper/dna-seq-variant-analysis
---

# LongBench: a bulk and single-cell reference dataset for benchmarking long-read RNA sequencing

## 기본 정보

- Citation key: `youLongBenchLongReadRNA2026`
- Item type: journalArticle
- Authors: Y. You, A. N. Solano, J. Lancaster 외
- Source: Nature Methods, 2026-12-17
- Original: [10.1038/s41592-026-03353-x](https://doi.org/10.1038/s41592-026-03353-x)
- 주 카테고리: `Transcriptomics / Platform`
- 관련 카테고리: `Bulk RNA-seq`, `scRNA-seq`, `DNA-seq / Variant Analysis`
- 확인 자료: Nature Methods 논문 페이지와 PubMed, PMID 43206566

## 1. 한 줄 요약

같은 사람 폐암 세포주에서 bulk, single-cell, single-nucleus RNA-seq를 비교해 long-read 플랫폼과 시료 유형에 따른 측정 차이를 보여준다.

## 2. 연구 질문

유전자 발현, isoform 사용량과 allele-specific 결과가 RNA-seq 프로토콜을 바꿔도 어느 수준까지 일치하는가?

## 3. 데이터와 방법

사람 폐암 세포주 8종 및 합성 spike-in으로 ONT PCR cDNA, ONT direct RNA, PacBio Kinnex와 Illumina short-read 참조를 구축했다. 검출·정량·차등발현·isoform 사용량·변이 검출 및 allele-specific 신호를 평가했다.

## 4. 핵심 결과

- 유전자 수준의 차등분석은 플랫폼 간 일치도가 높았다. 개별 전사체와 isoform에서는 길이와 플랫폼에 따른 차이가 더 컸다.
- 신뢰도 높은 feature의 single-cell pseudobulk는 bulk와 비교적 잘 일치했다. Single-nucleus에서는 feature 검출이 줄었다.

## 5. 한계

세포주와 지정된 시퀀싱 chemistry의 비교다. 세포 조성이 복잡한 환자 조직에서는 입력 RNA 품질과 플랫폼별 편향을 다시 평가해야 한다.

## 6. 재현 또는 활용 포인트

공개 GSE303762와 [분석 코드](https://github.com/youyupei/LongBench_workflow)로 프로토콜 간 차이를 재현하고, depth를 맞춘 뒤 유전자와 isoform 수준의 일치도를 각각 기록한다.

## 7. Transcriptomics·신장이식 연구와의 연결

신장이식 생검의 bulk와 냉동 조직 nuclei를 비교할 때, 유전자 수준에서 재현되는 신호와 특정 플랫폼에서만 검출되는 isoform·allele 신호를 구별하는 데 참고할 수 있다.
