---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
- paper/dna-seq-variant-analysis
- paper/gwas
---

# Pangenome-guided population and targeted-level structural variant genotyping from long reads with SVTP

## 기본 정보

- Citation key: `huSVTPPangenomeGenotyping2026`
- Item type: preprint
- Authors: H. Hu, Z. Jiang, T. Jiang, H. Feng, G. Wang
- Source: bioRxiv v1, 2026-12-20
- Original: [10.64898/2026.12.14.773774](https://doi.org/10.64898/2026.12.14.773774)
- 주 카테고리: `DNA-seq / Variant Analysis`
- 관련 카테고리: `GWAS`
- 확인 자료: bioRxiv 본문 및 API 서지

## 1. 한 줄 요약

팬게놈의 위상화 haplotype과 실제 long read 증거를 결합해 이미 정의된 구조변이의 유전형을 추정한다.

## 2. 연구 질문

반복서열이나 가까운 구조변이가 함께 있는 좌위에서 단일 참조 기반 genotyping의 불확실성을 줄일 수 있는가?

## 3. 데이터와 방법

SVTP는 국소 read 증거에 팬게놈 haplotype 정보를 결합한다. GIAB HG002의 복잡한 유전자 참조, 1000 Genomes의 ONT 시료 100개, 독립 HGSVC 패널의 대립유전자 빈도를 이용해 평가했다.

## 4. 핵심 결과

저자 비교에서 100명 코호트의 유전형 완결도가 가장 높았고 실행 시간은 비교 방법에 따라 44–55% 줄었다. 273개 난해 유전자 영역을 다룬 HG002-CMRG 비교에서 48×의 유전형 일치도는 HiFi 98.1%, ONT 93.1%였다.

## 5. 한계

사전에 정의한 SV 카탈로그와 팬게놈의 haplotype 대표성에 의존한다. 단일 표준 시료의 정확도를 다른 집단이나 깊이에 그대로 적용하기 어렵다.

## 6. 재현 또는 활용 포인트

[공개 코드](https://github.com/coopsor/SVTP)와 고정한 SV 카탈로그로 깊이 및 인접 변이 유무별 일치도, 누락률과 집단별 대립유전자 빈도를 비교한다.

## 7. Transcriptomics·신장이식 연구와의 연결

공여자와 수혜자의 복잡 좌위에서 신뢰할 수 있는 유전형을 얻은 뒤, 같은 환자의 생검 발현과 연결할 후보 구조변이를 탐색할 수 있다.
