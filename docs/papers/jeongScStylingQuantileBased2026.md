---
type: paper
status: reference
rag_priority: high
updated: '2026-12-17'
tags:
- wiki/paper
- research/single-cell-foundation-model
---

# scStyling: quantile-based transformation of bulk RNA-seq into single-cell-like profiles

약물 반응을 예측할 때 scGPT 임베딩의 이점은 입력 분포에 따라 달라졌다. 단일세포 데이터의 분포에 맞춘 뒤에야 같은 분류기에서 발현값을 직접 쓴 결과를 소폭 앞섰다.

## 기본 정보

- Sinae Jeong, Sejin Park, Hyunju Lee · _BMC Bioinformatics, 2026, 27, 294_
- [DOI 10.1186/s12859-026-06602-0](https://doi.org/10.1186/s12859-026-06602-0) · [PubMed 43079245](https://pubmed.ncbi.nlm.nih.gov/43079245/)
- Citation key: `jeongScStylingQuantileBased2026`

## 실험 설계

GDSC 암 세포주 961개의 발현값과 약물 반응으로 학습하고, 약물 13종을 포함한 단일세포 데이터셋 18개에서 평가했다. 여기서 *Bulk*는 이미 RMA 정규화를 거친 발현값이다. *scStyleBulk*는 단일세포 참조 데이터의 분포에 맞춰 이를 분위수 기반으로 변환한 값이다.

## 같은 분류기에서 입력만 비교하기

[원문 표 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13794334/#Tab1)의 단순 분류기 결과를 뽑았다. 각 수치는 18개 평가 데이터셋의 평균이다. 같은 행을 가로로 비교하면 임베딩의 효과를, 같은 열을 세로로 비교하면 전처리의 효과를 읽을 수 있다.

| 학습 데이터 | 발현값 AUROC | scGPT AUROC | 발현값 F1 | scGPT F1 |
| --- | ---: | ---: | ---: | ---: |
| Bulk | 0.6111 | 0.4718 | 0.5444 | 0.4168 |
| scStyleBulk | 0.6522 | **0.6599** | 0.5852 | **0.6009** |

분포를 맞춘 뒤 임베딩에 따른 평균 AUROC 차이는 **+0.0077**이다. scGPT 열에서 0.4718에서 0.6599로 오른 값은 입력 변환에 따른 차이다. 두 수치는 서로 다른 질문에 답한다.

## 신장이식으로 옮길 때의 한계

이 비교에서는 평가할 단일세포 데이터셋 자체를 각각 분포 추정의 참조로 사용했다. 새 환자나 새 기관의 발현 분포를 미리 볼 수 없는 상황에서는 훈련 자료에서 정한 참조를 고정해 성능을 다시 확인해야 한다. 다른 분류기와 다른 임베딩에서는 이점의 방향도 달랐다.

## 공개 자료

[Zenodo 가공 데이터](https://doi.org/10.5281/zenodo.17287489) · [논문 전체](https://pmc.ncbi.nlm.nih.gov/articles/PMC13794334/)

## 관련 문서

[Project · 발현값과 foundation model 임베딩](../project/index.md#embeddings) · [Microarray에서 scRNA로 전이한 실험](../reports/microarray-to-scrna-prognosis-adapter.md) · [scGPT](cuiScGPTFoundation2024.md)
