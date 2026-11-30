---
type: paper
status: reference
rag_priority: medium
updated: '2026-11-30'
tags:
- wiki/paper
---

# Mixture-of-Loops Transformer

## 기본 정보

- Citation key: `zhuMixtureLoopsTransformer2026`
- Item type: preprint
- Authors: Lianghui Zhu; Shijie Wang; Xinggang Wang; Jinze Bai; Bo Wang; Xiang Bai
- Source: arXiv v1, posted 2026-11-25
- Original: [arXiv:2611.34923](https://arxiv.org/abs/2611.34923); [code](https://github.com/hustvl/MoLT)
- 주 카테고리: `LLM / Transformer`

## 1. 한 줄 요약

MoLT는 looped Transformer에서 층·loop 사이에 무엇을 넘길지를 KV memory로 재설계하고, U-shaped 실행으로 사용하지 않는 decoder traversal을 건너뛰어 parameter reuse와 추론 효율을 함께 노린 구조다.

## 2. 연구 질문

같은 층을 반복 사용하는 looped Transformer가 비반복 모델보다 효율적이면서도 충분한 표현력을 갖도록 loop 사이 정보 흐름을 어떻게 설계할 수 있는가?

## 3. 데이터와 방법

Mixture-of-Loops Attention은 depth와 loop를 가로질러 KV를 선택적으로 재사용한다. MoLT-R은 residual stream과 local KV를 유지하고, MoLT-KV는 embedding에서 다시 시작해 이전 loop의 memory KV를 읽는다. U-MoLT는 memory construction과 prediction readout을 분리한다. 700M·1.5B dense 및 3B MoE 모델을 400B token으로 사전학습하고, Qwen3.5-0.8B-Base를 100B token으로 계속 학습해 OLMo3와 matched baseline에 비교했다.

## 4. 핵심 결과

- 700M 설정에서 OLMo3보다 validation cross-entropy 기준 token efficiency가 1.7배 높았다고 보고했다.
- 3B MoE에서 10개 domain perplexity를 0.75 낮추고 10개 task 평균 정확도를 2.1%p 높였다.
- 약 113M 규모에서 선택한 hybrid 설정은 비반복 OLMo3와 비슷한 지연시간을 보였다.

## 5. 한계

Preprint이며 주요 scaling 결과는 700M–3B 범위와 저자 학습 recipe에 기반한다. 작은 S-size 모델의 latency가 대규모 배포, 긴 context, 다양한 hardware에서도 유지되는지는 별도 검증이 필요하다.

## 6. 재현 또는 활용 포인트

동일 parameter·training-token·FLOP budget에서 non-looped, 단순 weight sharing, recurrent-depth baseline과 비교한다. Token efficiency와 함께 실제 wall-clock, memory traffic, loop 수별 품질, batch별 decode latency를 기록한다.

## 7. Transcriptomics·신장이식 연구와의 연결

제한된 GPU에서 omics·임상 언어모델을 반복층 구조로 배포할 때 후보가 될 수 있다. 다만 gene token이나 longitudinal transplant record에서 loop memory가 희귀 rejection 근거를 보존하는지는 별도 task로 검증해야 한다.

## 8. 관련 키워드

- looped Transformer
- KV memory reuse
- parameter sharing
- efficient inference

## 9. Bibliography

Zhu, Lianghui, et al. “Mixture-of-Loops Transformer.” _arXiv_, 2026. [https://arxiv.org/abs/2611.34923](https://arxiv.org/abs/2611.34923).
