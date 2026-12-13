---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-13'
tags:
- wiki/paper
- paper/gwas
- paper/scrna-seq
---

# Ancestry-aware GWAS and functional annotation implicates novel Acute Lymphoblastic Leukemia risk genes

## 기본 정보

- Citation key: `langieAncestryAwareALLGWAS2026`
- Item type: preprint
- Authors: J. Langie, Y. Li, Z. E. Zhang 외
- Source: medRxiv preprint v1, 2026-12-09
- Original: [10.64898/2026.12.08.26369989](https://doi.org/10.64898/2026.12.08.26369989)
- 주 카테고리: `GWAS`
- 관련 카테고리: `scRNA-seq`

## 1. 한 줄 요약

Latino ALL 자료에서 표준 GWAS와 local-ancestry 방법을 비교하고, 독립 재현과 single-cell eQTL을 결합해 위험 유전자를 좁혔다.

## 2. 연구 질문

Local ancestry를 고려한 검정과 기능 자료가 표준 GWAS에 더해 재현 가능한 ALL 위험 좌위와 후보 유전자를 찾는 데 도움이 되는가?

## 3. 데이터와 방법

Latino 환자 3,813명과 대조군 12,759명으로 표준 GWAS, Tractor 및 ancestry–genotype intersection-union test를 비교했다. 다인종 표본에서 후보를 재검증한 뒤 fine-mapping, single-cell eQTL colocalization, ensemble SNP-to-gene 연결을 적용했다.

## 4. 핵심 결과

- 기존 위험 변이는 표준 GWAS에서 더 잘 검출되는 경우가 많았다. 일부 좌위는 ancestry-aware 방법에서 더 강한 신호를 보였다.
- 잠재적 신규 신호 5개 중 chr3p24.2와 chr14q23.3이 독립 다인종 패널에서 재현됐다. XBP1과 TOP2B는 기능 검증이 필요한 후보로 제시됐다.

## 5. 한계

보류 패널에서 모든 후보가 재현되지는 않았다. Ancestry별 표본 규모와 LD 추정이 fine-mapping에 영향을 주고, colocalization 결과만으로 인과 유전자를 확정하기 어렵다.

## 6. 재현 또는 활용 포인트

표준 GWAS와 local-ancestry 검정을 동일 cohort에서 비교하고, ancestry별 LD와 효과 방향을 확인한다. 재현된 좌위에서 기능 근거가 합의하는 정도를 기록한다.

## 7. Transcriptomics·신장이식 연구와의 연결

다인종 donor·recipient 자료의 graft outcome GWAS와 immune·kidney cell-type eQTL을 연결하는 설계에 참고할 수 있다. Donor와 recipient genotype의 효과와 각 ancestry의 LD를 구분한다.
