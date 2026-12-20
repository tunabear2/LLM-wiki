---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-20'
tags:
- wiki/paper
- paper/scrna-seq
- paper/dna-seq-variant-analysis
---

# scVarSim enables nucleotide-resolution simulation of single-cell transcriptomes

## 기본 정보

- Citation key: `wangScVarSimNucleotideSimulation2026`
- Item type: preprint
- Authors: W. Wang, R. Yamamoto, J. J. Li, X. Xiao
- Source: bioRxiv preprint v1, 2026-12-18
- Original: [10.64898/2026.12.15.774305](https://doi.org/10.64898/2026.12.15.774305)
- 주 카테고리: `scRNA-seq`
- 관련 카테고리: `DNA-seq / Variant Analysis`
- 확인 자료: bioRxiv 공식 초록

## 1. 한 줄 요약

염기 단위 정답을 갖는 scRNA-seq read를 모의 생성해 유전 변이, 체세포 변이와 RNA editing 사이의 오탐을 평가한다.

## 2. 연구 질문

같은 RNA read에 섞이는 유전 변이와 RNA editing을 검출 도구가 얼마나 잘 구별하는가?

## 3. 데이터와 방법

Haplotype, allele-specific expression, splicing, 클론 계통 및 세포 집단별 RNA editing을 모형화하고 실제 read coverage와 sequencing 오류 패턴을 반영했다. 정답 변이를 가진 모의 read로 검출 방법 10개를 비교했다.

## 4. 핵심 결과

유전 변이와 RNA editing은 서로의 주요 오탐 원인이었으며 깊이를 늘려도 문제가 남았다. 도구별 성능은 annotation의 완전성과 유전체 문맥에 따라 달랐다. 세포 집단별 RNA editing이 체세포 변이로 분류되는 경우도 있었다.

## 5. 한계

정답은 시뮬레이터의 가정에 의존한다. 다른 protocol이나 조직의 변이 호출 성능은 독립 genotype 자료로 확인해야 한다.

## 6. 재현 또는 활용 포인트

관심 데이터의 depth·오류 분포를 반영하고, annotation과 edit·variant 비율별로 오탐을 나눈다. RNA 추정 변이는 paired DNA genotype과 비교한다.

## 7. Transcriptomics·신장이식 연구와의 연결

이식 조직에서 scRNA-seq로 donor·recipient 기원을 분리하거나 allele-specific expression을 해석할 때 RNA editing과 depth 불균형에 따른 오류를 점검할 수 있다.
