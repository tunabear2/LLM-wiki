---
type: paper
status: reference
rag_priority: high
updated: '2026-11-30'
tags:
- wiki/paper
---

# CellBench: task-dependent performance and generalization limits of single-cell foundation models

## 기본 정보

- Citation key: `xuCellBenchTaskDependent2026`
- Item type: preprint
- Authors: Y. Xu; Y. Li; Y. Yuan; Q. Xia; H. Tao; F. Hu; Z. Zang
- DOI: 10.64898/2026.04.01.714123
- URL: [Link](https://doi.org/10.64898/2026.04.01.714123)
- Source/date: bioRxiv revised v3, 2026-11-23; backfilled 2026-11-30

## 1. 한 줄 요약

CellBench는 frozen scFM embedding을 tissue·species·perturbation task에서 비교해 성능 이득이 task와 pretraining overlap 통제에 크게 의존함을 보인다.

## 2. 왜 중요한가

Human-pretrained representation은 supervised mouse 분석으로 transfer됐지만 unseen perturbation의 genome-wide absolute error에서는 no-change baseline을 넘지 못했다. Model size나 보고된 pretraining 규모도 성능을 안정적으로 예측하지 않았고, pretraining record와 sample·donor identifier가 겹치는 cohort를 제외하면 annotation 이득이 감소했다.

## 3. 내 연구에 연결할 점

Kidney rejection benchmark는 donor·sample lineage overlap을 먼저 감사하고 annotation, perturbation, GRN task를 분리해야 한다. 특히 cross-species 또는 cross-center 이득을 주장할 때 raw/PCA·no-change baseline과 완전한 donor holdout이 필요하다.

## 4. Bibliography

Xu, Y., et al. "CellBench: task-dependent performance and generalization limits of single-cell foundation models." _bioRxiv_, 2026. [https://doi.org/10.64898/2026.04.01.714123](https://doi.org/10.64898/2026.04.01.714123).
