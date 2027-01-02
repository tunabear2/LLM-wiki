---
type: paper
status: reference
rag_priority: medium
updated: '2027-01-02'
tags:
- wiki/paper
---

# CellCodex: An LLM-Based Virtual Cell for Genetic and Pharmacological Perturbations

## 기본 정보

- Citation key: `hongCellCodexLLMVirtualCell2026`
- Item type: preprint
- Authors: M. Hong
- Source/date: arXiv v1, 2026-12-30
- Original: [10.48550/arXiv.2612.48313](https://doi.org/10.48550/arXiv.2612.48313)
- URL: [원문](https://arxiv.org/abs/2612.48313v1)

## 1. 한 줄 요약

CellCodex는 기존 실험 반응과 참고 자료를 검색하는 동결 언어모델로 자극 후 발현이 증가하거나 감소할 유전자를 순위화한다.

## 2. 데이터·방법과 결과

학습용 실험 자료를 정량 데이터베이스와 참조 문서로 만들고, 보류한 유전적·약물 자극 960개에서 직접 질의 및 과제 전용 모델과 비교했다. 저자들은 직접 질의보다 발현 변화의 방향 F1이 높았다고 보고했다. 예측 출력은 방향별 유전자 목록이다.

## 3. Transcriptomics·신장이식 연구와의 연결

이식 유래 세포에서 실험 자료 검색이 주는 이득을 평가할 때 환자와 자극을 분리하고, 검색 단독 기준선 및 측정 발현과의 방향 일치도를 비교할 수 있다.
