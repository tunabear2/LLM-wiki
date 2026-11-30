---
type: paper
status: reference
rag_priority: high
updated: '2026-11-30'
tags:
- wiki/paper
---

# GNEval: A Context-Specific Benchmark for Gene Network Inference with Single-Cell Foundation Models

## 기본 정보

- Citation key: `huGNEvalContextSpecific2026`
- Item type: preprint
- Authors: T. Hu; W. Wu; Z. Qin; C. Su
- DOI: 10.64898/2026.11.25.769274
- URL: [Link](https://doi.org/10.64898/2026.11.25.769274)
- Source/date: bioRxiv v1, posted 2026-11-27

## 1. 한 줄 요약

GNEval은 11개 model의 21개 gene representation·association score를 기능적 근거와 14개 Perturb-seq dataset에서 비교해 scFM-derived network의 task 의존성을 보인다.

## 2. 왜 중요한가

Gene Ontology와 Perturb-seq 기반 ranking은 거의 상관되지 않았고, context-independent representation은 기능 관계에, context-dependent association은 perturbation-associated differential expression 회수에 더 유리했다. Domain-specific method는 두 근거 사이에서 더 균형적인 성능을 보였다.

## 3. 내 연구에 연결할 점

Rejection GRN은 GO consistency와 실제 perturbation evidence를 별도 endpoint로 평가해야 한다. scFM attention이나 embedding network를 단일 규제망으로 확정하지 말고 renal context의 domain-specific baseline과 결합하는 편이 안전하다.

## 4. Bibliography

Hu, T., W. Wu, Z. Qin, and C. Su. "GNEval: A Context-Specific Benchmark for Gene Network Inference with Single-Cell Foundation Models." _bioRxiv_, 2026. [https://doi.org/10.64898/2026.11.25.769274](https://doi.org/10.64898/2026.11.25.769274).
