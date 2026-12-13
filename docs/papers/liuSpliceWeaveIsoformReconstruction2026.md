---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-13'
tags:
- wiki/paper
- paper/bulk-rna-seq
- paper/transcriptomics-platform
---

# Integrating short- and long-read RNA sequencing for isoform reconstruction and splicing analysis with SpliceWeave

## 기본 정보

- Citation key: `liuSpliceWeaveIsoformReconstruction2026`
- Item type: preprint
- Authors: G. Liu, N. Xiao, Y. Shi 외
- Source: bioRxiv preprint v1, 2026-12-07
- Original: [10.64898/2026.12.07.771841](https://doi.org/10.64898/2026.12.07.771841)
- 주 카테고리: `Bulk RNA-seq`
- 관련 카테고리: `Transcriptomics / Platform`

## 1. 한 줄 요약

Short-read junction 정보와 long-read intron chain을 결합해 splice-site 오류 수정, isoform 재구성·정량, differential splicing을 한 흐름에서 수행한다.

## 2. 연구 질문

서로 다른 read 길이가 제공하는 정보를 결합하면 여러 데이터셋에서 isoform의 구조와 상대 발현을 더 정확하게 복원할 수 있는가?

## 3. 데이터와 방법

SpliceAI 점수로 부적절한 junction 이동 후보를 걸러내고, 여러 junction을 잇는 read로 경쟁 intron chain을 구분한다. 두 read 유형을 결합해 isoform abundance를 추정하고, splicing event별 분기를 지지하는 fragment를 집계한다. Mouse simulation과 외부 데이터로 검증했다.

## 4. 핵심 결과

- 5개 외부 데이터셋에서 잘못된 splice-site 평가 구간 1,132개 중 758개를 복원했다. 차순위 FLAIR보다 135개 많았다.
- HCC827 Sequin에서 exact-chain precision이 가장 높았고, abundance benchmark 5개 중 4개에서 유전자 내 isoform 비율 오차가 가장 작았다. 깊이를 4분의 1로 줄인 평가에서는 알려진 변화 18개 중 9개를 검출했다.

## 5. 한계

검증 범위가 해당 simulation과 비교 데이터에 한정되며, 저심도에서는 알려진 변화도 상당수 놓쳤다. 조직·read chemistry·annotation이 바뀌면 junction과 chain 성능을 다시 확인해야 한다.

## 6. 재현 또는 활용 포인트

기존 long-read 단독 분석과 동일 sample의 hybrid 분석을 비교한다. Junction 정확도, intron-chain precision, 유전자 내 isoform 비율, 깊이별 검출률을 각각 측정한다.

## 7. Transcriptomics·신장이식 연구와의 연결

Allograft biopsy 일부에 paired short·long read가 있을 때 rejection이나 injury 연관 isoform의 구조와 사용량을 교차 확인할 수 있다. 관측이 희박한 biopsy에서는 변화를 검출하지 못한 경우를 별도로 표시한다.
