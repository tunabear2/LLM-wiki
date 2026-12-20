---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-20'
tags:
- wiki/paper
- paper/dna-seq-variant-analysis
- paper/gwas
---

# A catalog of genetic variation in the MHC region obtained by whole-genome sequencing of public datasets

## 기본 정보

- Citation key: `andradePhasedMHCVariantCatalog2026`
- Item type: preprint
- Authors: H. S. Andrade, N. S. B. Silva, A. S. Marostica 외
- Source: bioRxiv preprint v1, 2026-12-18
- Original: [10.64898/2026.12.17.773841](https://doi.org/10.64898/2026.12.17.773841)
- 주 카테고리: `DNA-seq / Variant Analysis`
- 관련 카테고리: `GWAS`
- 확인 자료: bioRxiv 공식 초록

## 1. 한 줄 요약

여러 집단의 WGS에서 고해상도 HLA 형과 MHC 전역의 위상화된 변이를 같은 참조 좌표로 정리했다.

## 2. 연구 질문

MHC에서 정렬 편향을 줄이고 HLA allele과 주변 변이를 한 haplotype 단위로 비교할 수 있는가?

## 3. 데이터와 방법

1000 Genomes Project, Human Genome Diversity Project와 브라질 SABE의 5,352명 WGS를 사용했다. hla-mapper로 read를 재정렬하고 변이 호출, read-aware 및 통계적 phasing, HLA allele 복원을 수행했다.

## 4. 핵심 결과

- GRCh38 기준 MHC 3.45 Mb의 위상화된 SNP·indel과 16개 HLA 및 비-HLA 유전자의 최대 4-field allele call을 제공한다.
- 독립 HLA typing 및 long-read 데이터와의 비교가 HLA 호출과 확장 haplotype의 정확도를 뒷받침했다.

## 5. 한계

참조 자료의 인구집단 구성과 allele 빈도에 따라 희귀 haplotype의 신뢰도와 이식 코호트로의 전이성이 달라질 수 있다.

## 6. 재현 또는 활용 포인트

HLA allele 표기와 GRCh38 정렬을 통일하고, 분석 대상 집단별로 orthogonal typing 일치도와 phasing을 확인한다.

## 7. Transcriptomics·신장이식 연구와의 연결

Donor·recipient의 고해상도 HLA mismatch와 주변 MHC 변이를 함께 정리한 뒤, biopsy RNA의 면역 활성 또는 graft outcome과 연결하는 연구에 사용할 수 있다.
