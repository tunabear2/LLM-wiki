---
type: paper
status: reference
rag_priority: medium
updated: '2026-11-30'
tags:
- wiki/paper
---

# Stratified Benchmark of Short- and Long-Read Small-Variant Calling

## 기본 정보

- Citation key: `zhangStratifiedBenchmarkPerformance2026`
- Item type: preprint
- Authors: Xinyu Zhang; Yu H. Liu; Yuxin Wang; Xiang M. Zhou
- Source: bioRxiv v1, posted 2026-11-27
- Original: [DOI 10.64898/2026.11.26.769538](https://doi.org/10.64898/2026.11.26.769538)
- 주 카테고리: `DNA-seq / Variant Analysis`

## 1. 한 줄 요약

HG002에서 Illumina와 PacBio HiFi small-variant caller를 genomic context별로 분해해, low-mappability·segmental duplication에서 short-read 오류의 주된 원인이 depth 부족보다 ambiguous read placement임을 보인 benchmark다.

## 2. 연구 질문

Short read와 long read의 SNP·indel 성능 차이는 어떤 genomic context에서 커지며, 그 차이를 만드는 구체적 mapping 조건은 무엇인가?

## 3. 데이터와 방법

Genome in a Bottle HG002의 Illumina short-read와 PacBio HiFi long-read data에서 여러 variant caller를 비교했다. High-confidence, low-mappability, segmental duplication 등 region strata와 sequencing depth, indel length를 나누고, 반복 구간 내부 위치·가장 가까운 paralog와의 identity·paralogous sequence variant까지의 거리와 read-placement ambiguity를 분석했다.

## 4. 핵심 결과

- High-confidence region에서는 두 platform 모두 거의 완전한 정확도를 보였다.
- Low-mappability와 segmental duplication에서는 short-read recall이 낮았고 depth를 늘려도 격차가 지속됐다.
- 긴 반복 구간의 내부, 높은 paralog identity, paralog-specific marker에서 먼 위치일수록 short-read recall 저하와 ambiguous mapping이 함께 증가했다.

## 5. 한계

한 HG002 reference sample의 small variant benchmark이며 ancestry·sample quality·library 조건의 다양성이 제한된다. Structural variant와 임상 sample의 mosaicism·low VAF는 직접 다루지 않았다.

## 6. 재현 또는 활용 포인트

Caller 전체 평균만 보지 말고 GIAB stratification BED별 precision·recall을 보고한다. Depth downsampling, mapping-quality distribution, paralog-specific marker 거리, indel length를 분리하고 short-read 추가 depth와 long-read 전환의 비용 대비 이득을 비교한다.

## 7. Transcriptomics·신장이식 연구와의 연결

Donor·recipient WGS에서 모든 sample을 long read로 바꾸기보다 HLA 주변, duplicated immune gene, expression outlier locus처럼 short-read mapping이 구조적으로 어려운 영역을 선별하는 근거가 된다. Candidate variant는 ASE·eQTL 및 orthogonal sequencing으로 검증해야 한다.

## 8. 관련 키워드

- variant-calling benchmark
- short-read sequencing
- PacBio HiFi
- segmental duplication

## 9. Bibliography

Zhang, Xinyu, et al. “A Stratified Benchmark Reveals Distinct Short- and Long-Read Performance Gradients within Difficult Genomic Regions.” _bioRxiv_, 2026. [https://doi.org/10.64898/2026.11.26.769538](https://doi.org/10.64898/2026.11.26.769538).
