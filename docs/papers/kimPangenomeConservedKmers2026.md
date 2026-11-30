---
type: paper
status: reference
rag_priority: medium
updated: '2026-11-30'
tags:
- wiki/paper
---

# Pangenome-Conserved K-mers for Tandem-Repeat Mutation Calling

## 기본 정보

- Citation key: `kimPangenomeConservedKmers2026`
- Item type: preprint
- Authors: E. R. Kim; Heng Li
- Source: bioRxiv v1, posted 2026-11-28
- Original: [DOI 10.64898/2026.11.23.762899](https://doi.org/10.64898/2026.11.23.762899)
- 주 카테고리: `DNA-seq / Variant Analysis`

## 1. 한 줄 요약

TRumut은 tandem repeat 양쪽의 pangenome-conserved k-mer를 anchor로 사용해 alignment 없이 long read의 repeat length를 측정하고 de novo·somatic mutation을 sequencing artifact와 구분한다.

## 2. 연구 질문

Long read가 repeat를 가로지르더라도 alignment와 sequencing error 때문에 어려운 de novo·somatic tandem-repeat mutation을 안정적으로 검출할 수 있는가?

## 3. 데이터와 방법

각 tandem repeat 양쪽에서 pangenome에 보존된 k-mer pair를 찾아 read와 sample 사이 length variation을 직접 측정한다. Alignment를 사용하지 않고, 반복적으로 나타나는 sequencing error를 분석해 mutation과 artifact를 나누는 threshold를 정했다. 4-generation pedigree와 10개 cancer cell line에서 평가했다.

## 4. 핵심 결과

- Pedigree와 cancer cell line에서 de novo·somatic tandem-repeat mutation을 검출했다고 보고했다.
- Event clonality를 분류하고 반복적으로 변이되는 locus를 찾았다.
- Alignment artifact를 피하는 k-mer-anchored calling 전략을 제시했다.

## 5. 한계

Preprint이며 conserved anchor를 확보할 수 있는 repeat에 적용 범위가 제한될 수 있다. 실증이 pedigree와 cancer cell line 중심이라 diverse clinical sample, low VAF, 여러 long-read chemistry에서의 독립 검증이 필요하다.

## 6. 재현 또는 활용 포인트

Anchor uniqueness와 pangenome version을 고정하고, read depth·repeat length·motif·platform별 false positive를 보고한다. Alignment-based tandem-repeat caller 및 orthogonal PCR/assembly truth와 비교하고 pedigree의 Mendelian consistency를 확인한다.

## 7. Transcriptomics·신장이식 연구와의 연결

Donor·recipient의 repeat variation이나 면역억제 후 clonal expansion을 long-read WGS로 조사할 때 보완적 caller가 될 수 있다. Rejection과 연결하려면 repeat call이 ASE·expression outlier를 설명하는지 확인하고 별도 assay로 검증해야 한다.

## 8. 관련 키워드

- tandem repeat
- long-read sequencing
- pangenome k-mer
- somatic mutation

## 9. Bibliography

Kim, E. R., and Heng Li. “Pangenome-Conserved K-mers Enable Accurate De Novo and Somatic Tandem Repeat Mutation Calling from Long Reads.” _bioRxiv_, 2026. [https://doi.org/10.64898/2026.11.23.762899](https://doi.org/10.64898/2026.11.23.762899).
