---
type: paper
status: reference
rag_priority: medium
updated: '2027-01-02'
tags:
- wiki/paper
---

# Learning each cell’s fate from unpaired single-cell snapshots with a self-coupled generative model

## 기본 정보

- Citation key: `qiuScCoupleUnpairedSingleCellFates2026`
- Item type: preprint
- Authors: M. Qiu, R. Zhang, Y. Xu, K. Tsingas, G. Zheng, Y. Chen, Y. Ding, Q. Long, T. Chen
- Source/date: bioRxiv v1, first publication in Europe PMC 2026-12-22; indexed 2026-12-31
- Original: [10.64898/2026.12.20.775667](https://doi.org/10.64898/2026.12.20.775667)
- URL: [원문](https://www.biorxiv.org/content/10.64898/2026.12.20.775667v1)

## 1. 한 줄 요약

scCouple은 서로 짝지어지지 않은 단일세포 시점 자료를 사전학습해 개별 세포가 선택할 수 있는 여러 운명의 확률을 추정한다.

## 2. 데이터·방법과 결과

생성한 후속 세포와 이후 시점의 관측 세포를 대응시켜 세포별 예측 목표를 구성했다. 조혈 계통 추적 자료에서 개별 세포 운명의 정보량과 클론 편향을 평가했고, 사전학습 모델의 소형 어댑터를 인간 췌도 및 제브라피시 배아에도 적용했다. 집단 분포의 재현과 개별 세포 운명의 검증은 서로 다른 평가다.

## 3. Transcriptomics·신장이식 연구와의 연결

연속 이식 생검에서 환자별 면역세포 집단의 변화와 개별 세포의 전이 가설을 구분하고, 독립 시점이나 계통 증거가 있는 경우에만 개별 운명 예측을 검증할 수 있다.
