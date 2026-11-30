---
type: paper
status: reference
rag_priority: high
updated: '2026-11-30'
tags:
- wiki/paper
---

# VCBench: Benchmarking virtual cell models for in-the-wild perturbation response

## 기본 정보

- Citation key: `maoVCBenchBenchmarkingVirtual2026`
- Item type: preprint
- Authors: X. Mao; S. Zhang; Q. Wen; X. Wen; K. Jin; S. Xu; H. Wu; L. Yu; Y. Li; L. Bai; Q. Liu; N. Ding; S. Sun; Z. Gao; S. Chen
- arXiv: 2604.27646
- URL: [Link](https://arxiv.org/abs/2604.27646)
- Source/date: arXiv revised v2, 2026-11-23

## 1. 한 줄 요약

이 VCBench는 9개 virtual-cell model을 unseen cell line·donor·genetic/chemical perturbation과 cross-study transfer에서 평가해 복잡한 model이 선형 baseline을 일관되게 넘지 못함을 보인다.

## 2. 왜 중요한가

Broad transcriptional trend는 단순 baseline도 잘 맞췄지만 perturbation-specific effect 회수는 여전히 어려웠고, metric마다 model ranking이 크게 달라졌다. 기존의 다차원 scFM benchmark와 동명이나 별개의 in-the-wild perturbation benchmark이다.

## 3. 내 연구에 연결할 점

Renal cytokine·drug virtual-cell 평가는 donor와 cell type을 완전히 holdout하고 broad shift와 target-specific gene recovery를 분리해야 한다. Metric 하나의 우위를 임상적 utility로 해석하지 말고 task별 baseline과 uncertainty를 함께 보고해야 한다.

## 4. Bibliography

Mao, X., et al. "VCBench: Benchmarking virtual cell models for in-the-wild perturbation response." _arXiv_, 2026. [https://arxiv.org/abs/2604.27646](https://arxiv.org/abs/2604.27646).
