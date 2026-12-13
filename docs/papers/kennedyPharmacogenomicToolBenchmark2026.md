---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-13'
tags:
- wiki/paper
- paper/dna-seq-variant-analysis
---

# Comparative Evaluation of Pharmacogenomic Bioinformatic Tools Using Genome Sequencing Data and Orthogonal Genotyping in a Real-World Patient Cohort

## 기본 정보

- Citation key: `kennedyPharmacogenomicToolBenchmark2026`
- Item type: preprint
- Authors: A. Kennedy, J. Zhu, R. Manshaei, S. Scodellaro, R. H. Kim, R. K. Jobling, I. Cohn
- Source: bioRxiv preprint v1, 2026-12-11
- Original: [10.64898/2026.12.09.771191](https://doi.org/10.64898/2026.12.09.771191)
- 주 카테고리: `DNA-seq / Variant Analysis`

## 1. 한 줄 요약

실제 환자의 genome sequencing과 표적 genotyping을 대조해 약물유전체 diplotype calling의 유전자별 오차를 측정했다.

## 2. 연구 질문

Reference material 중심 평가에서 잘 드러나지 않는 pharmacogene 호출 오류가 임상 코호트와 독립 검사 비교에서 얼마나 나타나는가?

## 3. 데이터와 방법

소아 심장질환 환자 197명의 sequencing에서 Aldy, Stargazer, Cyrius를 사용해 6개 pharmacogene의 호출을 표적 genotyping과 비교했다. Diplotype과 그로부터 분류한 대사 phenotype의 일치도를 따로 평가했다.

## 4. 핵심 결과

- CYP2C19, CYP2C9, NUDT15, CYP3A5, TPMT의 diplotype 일치도는 Aldy와 Stargazer에서 95.9–100%였다.
- CYP2D6 일치도는 Stargazer 55%, Aldy 72%, Cyrius 81%였다. Copy number, hybrid allele, 비교 검사 범위 밖의 희귀 allele이 불일치의 원인이었다.

## 5. 한계

단일 소아 심장질환 코호트다. 표적 genotyping이 일부 희귀 allele을 포착하지 못했으므로 모든 불일치를 sequencing 도구의 오류로 간주하기 어렵다.

## 6. 재현 또는 활용 포인트

유전자별 diplotype·phenotype 일치율을 분리하고, copy-number·hybrid 불일치는 orthogonal assay로 판정할 수 있는 사례를 구분한다.

## 7. Transcriptomics·신장이식 연구와의 연결

이식 연구에서 CYP3A5 genotype을 약물 노출이나 RNA·graft outcome과 연결하기 전에, 같은 코호트에서 genotype 호출의 불확실성을 측정하는 설계에 참고할 수 있다.
