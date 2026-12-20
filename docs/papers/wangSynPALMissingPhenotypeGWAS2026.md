---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-20'
tags:
- wiki/paper
- paper/gwas
---

# A Synthetic Data-Assisted Likelihood Approach for Genome-wide Association Studies with Missing Discrete and Continuous Phenotypes

## 기본 정보

- Citation key: `wangSynPALMissingPhenotypeGWAS2026`
- Item type: preprint
- Authors: R. Wang, S. Song, X. Lin
- Source: medRxiv preprint v1, 2026-12-15
- Original: [10.64898/2026.12.13.26370337](https://doi.org/10.64898/2026.12.13.26370337)
- 주 카테고리: `GWAS`
- 확인 자료: medRxiv JATS 본문

## 1. 한 줄 요약

측정된 표현형이 일부에만 있는 GWAS에서, 대리변수로 예측한 값을 보정해 이산·연속 표현형의 추론에 활용한다.

## 2. 연구 질문

일부만 측정한 영상·오믹스·임상 표현형이 있을 때, 예측 표현형을 이용해 연관분석의 정밀도를 높이면서 추론의 타당성을 유지할 수 있는가?

## 3. 데이터와 방법

SynPAL은 코호트 전반의 대리변수로 만든 표현형 예측을 실제 관측 자료로 보정·증강해 likelihood를 적합한다. 기존 반지도 방법을 AIPW 틀에서 비교하고 시뮬레이션과 UK Biobank의 연속·이산 표현형에 적용했다.

## 4. 핵심 결과

- 완전무작위결측(MCAR)에서는 예측 모형이 잘못 지정돼도 추론 타당성과 점근적 효율 이득이 보장된다. 관측 변수에 따른 결측(MAR)에서는 증강 모형의 올바른 지정이 필요하다.
- 시뮬레이션 및 UK Biobank 비교에서 일부 기존 방법 대비 더 안정적인 추정과 효율 개선을 보고했다. 이산형 MCAR 실험에서는 당뇨병·유방암·전립선암 표현형을 무작위로 가렸다.

## 5. 한계

실제 결측을 설명할 관측 변수와 관측 표현형 자체가 필요하다. 무작위 마스킹 실험으로 적응증 기반 생검의 결측 메커니즘을 검증할 수는 없다.

## 6. 재현 또는 활용 포인트

관측 자료만 사용한 분석을 기준으로 두고, 결측 메커니즘과 대리변수 예측력이 달라질 때 추정량·표준오차·오탐률을 비교한다.

## 7. Transcriptomics·신장이식 연구와의 연결

분자 rejection phenotype을 일부 환자에서만 얻은 유전연관 연구의 설계에 참고할 수 있다. 생검 선택 과정이 관측 임상변수로 설명되는지 먼저 확인한다.
