---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-20'
tags:
- wiki/paper
- paper/gwas
---

# Powerful mapping of cis-genetic effects on gene expression across diverse populations identifies disease-critical genes

## 기본 정보

- Citation key: `akamatsuMAGEPROMultiAncestryEQTL2026`
- Item type: journalArticle
- Authors: K. Akamatsu, S. Golzari, T. Amariuta
- Source: Nature Genetics, 2026-12-18
- Original: [10.1038/s41588-026-02864-9](https://doi.org/10.1038/s41588-026-02864-9)
- 주 카테고리: `GWAS`
- 확인 자료: Nature Genetics 본문 및 PubMed, PMID 43212349

## 1. 한 줄 요약

여러 ancestry의 cis-eQTL 요약자료를 결합해 표본이 적은 집단이나 세포 유형의 유전적 발현 예측을 개선한다.

## 2. 연구 질문

다른 ancestry의 eQTL 정보를 함께 학습하면 표본이 작은 target ancestry의 발현 예측과 TWAS 유전자 우선순위화가 나아지는가?

## 3. 데이터와 방법

MAGEPRO는 target 집단에서 학습한 발현 모형과 다른 집단의 cis-eQTL 요약 가중치를 정규화한 선형 결합으로 적합한다. 시뮬레이션과 3개 ancestry의 8개 eQTL 코호트(평균 355명), 22개 표현형에 해당하는 66개 GWAS 요약 통계로 평가했다.

## 4. 핵심 결과

- 발현 예측에서 비교 방법보다 일관되게 높은 성능을 보고했다.
- 통합 TWAS에서 기존 미보고 유전자–형질 연관 2,331건을 보고했으며, 일부는 여러 ancestry에 걸쳐 재현됐다.

## 5. 한계

예측력은 eQTL 참조의 조직·세포 맥락, 표본 규모 및 ancestry 간 공유 신호에 의존한다. TWAS 연관에서 직접적인 인과 유전자를 확정하기는 어렵다.

## 6. 재현 또는 활용 포인트

Target ancestry의 holdout expression에서 단일 ancestry와 다중 ancestry 가중치의 예측력을 비교하고, TWAS hit의 colocalization과 독립 재현을 점검한다.

## 7. Transcriptomics·신장이식 연구와의 연결

Donor·recipient ancestry가 다양한 이식 자료에서 소규모 신장·면역 eQTL의 발현 모형을 보완하고, rejection GWAS 좌위를 우선순위화하는 데 참고할 수 있다.
