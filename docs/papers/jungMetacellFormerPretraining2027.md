---
type: paper
status: reference
rag_priority: medium
updated: '2027-01-02'
tags:
- wiki/paper
---

# Metacell pretraining accelerates and improves representation learning from single-cell transcriptomes

## 기본 정보

- Citation key: `jungMetacellFormerPretraining2027`
- Item type: preprint
- Authors: Y. Jung, I. Choi, E. Sung, J. Hwang, K. Song, I. Lee
- Source/date: bioRxiv v1, 2027-01-01
- Original: [10.64898/2026.12.21.775772](https://doi.org/10.64898/2026.12.21.775772)
- URL: [원문](https://www.biorxiv.org/content/10.64898/2026.12.21.775772v1)

## 1. 한 줄 요약

전사체가 비슷한 세포를 묶은 메타세포로 사전학습하면 희소성을 낮추고 단일세포 전사체 표현 학습을 빠르게 할 수 있다.

## 2. 데이터·방법과 결과

저자들은 T5 계열 Transformer와 잔차 MLP에서 메타세포 입력을 단일세포 입력과 비교했다. 메타세포 생성 비용을 포함한 세 에폭 학습은 전체 단일세포 학습보다 11.8배 빨랐고, 저자가 보고한 기능적 섭동 검색 평균 정밀도도 향상됐다. 단일세포 주석 성능은 비슷했으므로 희귀 상태에서는 집계로 신호가 희석되는지 별도로 확인할 필요가 있다.

## 3. Transcriptomics·신장이식 연구와의 연결

이식 생검의 환자·세포 유형 안에서 메타세포를 구성하고, 희귀 활성화 면역세포의 표지 신호와 외부 환자 분류 성능을 세포 단위 학습과 비교할 수 있다.
