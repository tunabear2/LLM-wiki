---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
- paper/llm-transformer
---

# The 2KB Token: Attending Directly to a Shared Cross-Layer KV Cache

## 기본 정보

- Citation key: `bicsiTwoKBTokenSharedKV2026`
- Item type: preprint
- Authors: L. Bicsi
- Source: arXiv v1, 2026-12-24
- Original: [10.48550/arXiv.2612.40502](https://arxiv.org/abs/2612.40502)
- 주 카테고리: `LLM / Transformer`
- 확인 자료: arXiv 본문과 실험 표

## 1. 한 줄 요약

모든 층의 KV 캐시를 토큰당 2 KB의 공유 int4 코드로 압축해 복원 없이 직접 attention을 계산한다.

## 2. 연구 질문

GPU 메모리가 제한된 긴 문맥 추론에서 캐시 압축과 읽기 감소를 함께 달성하면서 생성 품질을 얼마나 유지할 수 있는가?

## 3. 데이터와 방법

Qwen3-4B와 Llama-3.1-8B-Instruct의 가중치를 고정하고, 생성 시 분포에 대한 KL 자기증류로 선형 인코더와 디코더를 학습했다. 층마다 공유 코드의 일부를 순환해서 읽고 fused Triton 커널이 압축 공간에서 attention을 계산한다.

## 4. 핵심 결과

두 모델에서 토큰당 캐시가 64–72배 줄었고 LongBench 8개 과제의 평균 점수는 bf16 대비 98.8–99.3%를 유지했다. 24 GB L4의 실험에서 최대 동시 처리 배치는 32k 토큰 요청 64개였으며 최고 처리량은 bf16 대비 2.0–5.25배였다.

## 5. 한계

Prefill attention은 그대로 계산한다. 코덱의 고정 메모리 비용이 있고, 모델 규모와 위치 범위를 넓힌 품질 검증은 제한적이다.

## 6. 재현 또는 활용 포인트

공개 [KVBits 코드](https://github.com/hashgrid-labs/kvbits)로 같은 모델과 GPU에서 문맥 길이, 동시 요청 수, peak 메모리와 근거 검색 점수를 함께 비교한다.

## 7. Transcriptomics·신장이식 연구와의 연결

여러 생검 코호트의 긴 보고서를 로컬에서 질의할 때 캐시 절감과 코호트명·시점·수치 회수율을 함께 측정할 수 있다.
