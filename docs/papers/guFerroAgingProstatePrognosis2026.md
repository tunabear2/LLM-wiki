---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-20'
tags:
- wiki/paper
- paper/cancer-transcriptomics
- paper/bulk-rna-seq
- paper/scrna-seq
---

# Club-like epithelial enrichment of a ferro-aging gene signature in prostate adenocarcinoma, with FRG-relative prognostic gain comparable to senescence

## 기본 정보

- Citation key: `guFerroAgingProstatePrognosis2026`
- Item type: preprint
- Authors: Q. Gu, A. Yang, J. Pan 외
- Source: medRxiv preprint v1, 2026-12-18
- Original: [10.64898/2026.12.17.26370636](https://doi.org/10.64898/2026.12.17.26370636)
- 주 카테고리: `Cancer Transcriptomics / Clinical Prediction`
- 관련 카테고리: `Bulk RNA-seq`, `scRNA-seq`
- 확인 자료: medRxiv 공식 초록

## 1. 한 줄 요약

고정한 ferro-aging 발현 서명의 세포 유형과 예후 기여를 검증하고 senescence 서명 및 누수 없는 기준과 비교했다.

## 2. 연구 질문

Ferro-aging 발현 서명의 세포 위치가 코호트 간 재현되는가? 임상변수와 senescence 서명에 추가하는 예후 정보가 있는가?

## 3. 데이터와 방법

공개 전립선 scRNA-seq에서 고정된 95개 유전자 서명을 donor별로 평가하고 두 독립 코호트에서 재현했다. TCGA-PRAD bulk 발현과 progression-free interval 자료 460명·90건에 elastic-net Cox를 적용했다. Ferroptosis regulator 및 senescence 유전자 집합을 비교 기준으로 사용했다.

## 4. 핵심 결과

- Club-like 상피세포의 서명 강화가 독립 두 코호트 39명에서 재현됐다(통합 Hedges g 1.11).
- 검증 C-index는 ferro-aging 0.709, ferroptosis regulator 0.632, senescence 0.696이었다. 임상변수와 senescence 모델에 더했을 때 out-of-fold ΔC는 0.029(95% CI 0.001–0.060)였다.
- 6개 유전자 분류기의 중앙 AUROC는 누수를 허용한 선택에서 0.712, 누수를 막은 nested 평가에서 0.580이었다.

## 5. 한계

서명은 senescence와 겹친다. 외부 두 코호트의 고정 모델 이전은 효과 방향을 뒷받침하며, 임상 적용에 필요한 절대위험 보정이나 전향적 유용성은 별도 검증이 필요하다.

## 6. 재현 또는 활용 포인트

유전자 선택을 재표본화 안에서 수행하고, 임상 기준모형과 비교할 추가 C-index를 사전에 정한다. Bulk 예후 연관과 donor 수준의 세포 위치 재현을 각각 평가한다.

## 7. Transcriptomics·신장이식 연구와의 연결

이식 생검의 손상·세포노화 서명도 세포 유형별로 위치를 확인하고 임상·병리 변수 대비 예후 증분을 환자 단위 분리로 검증할 수 있다.
