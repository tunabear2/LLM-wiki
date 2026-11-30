---
type: paper
status: reference
rag_priority: medium
updated: '2026-11-30'
tags:
- wiki/paper
---

# State Space Attention: Learning Context-Dependent Memory Retention

## 기본 정보

- Citation key: `cakarStateSpaceAttention2026`
- Item type: preprint
- Authors: Ege Çakar; Cengiz Pehlevan
- Source: arXiv v1, posted 2026-11-25
- Original: [arXiv:2611.33625](https://arxiv.org/abs/2611.33625); [code](https://github.com/Ege-Cakar/State-Space-Attention)
- 주 카테고리: `LLM / Transformer`

## 1. 한 줄 요약

State Space Attention(SSA)은 새 context가 들어올 때 과거 chunk를 다시 점수화해 고정 크기 memory에 남길 표현을 학습하고, 남은 memory는 표준 attention으로 읽는 bounded-memory 구조다.

## 2. 연구 질문

KV cache를 context 길이에 비례해 늘리지 않고도 long-context retrieval과 reasoning에 필요한 과거 표현을 학습적으로 선택할 수 있는가?

## 3. 데이터와 방법

Memory scorer가 새 chunk와 기존 memory의 관련성을 다시 계산하고 고정 budget만 유지한다. Soft weighting에서 hard retention으로 전환하거나 처음부터 hard retention으로 학습하며, scorer에 신호를 주는 supervised recovery sample을 생성한다. Retrieval, variable tracking, multi-hop reasoning, language modeling에서 recurrent model, bounded-memory attention, full attention과 비교하고 400M parameter 모델을 pre/post-training했다.

## 4. 핵심 결과

- 다수 retrieval·reasoning task에서 full attention과 같거나 수 %p 이내 성능을 보였다고 보고했다.
- 같은 readable budget의 최근-token Transformer를 모든 long-context retrieval task에서 앞섰고, 약 4배 budget 모델과도 같거나 나은 결과를 보였다.
- Inference memory는 context 길이와 무관하게 고정된다.

## 5. 한계

소규모 언어모델에서 평가했으며 RULER에는 full attention과 뚜렷한 격차가 남았다. Learned retention이 분포 밖의 희귀 근거나 장기간 누적되는 실제 agent memory를 안전하게 보존하는지는 확인되지 않았다.

## 6. 재현 또는 활용 포인트

Readable-memory budget과 scorer 비용을 분리해 측정하고, 최근-window·KV eviction·retrieval memory와 같은 token budget에서 비교한다. 근거 위치와 희귀도별 recall, scorer가 버린 token의 유형, full-attention 대비 latency를 함께 기록한다.

## 7. Transcriptomics·신장이식 연구와의 연결

장기 추적 환자의 biopsy, 감염, 면역억제제, rejection event를 고정 memory로 요약하는 임상 모델에 응용할 수 있다. 희귀 rejection episode가 retention scorer에서 제거되지 않는지 event-level recall audit가 필수다.

## 8. 관련 키워드

- bounded memory
- long-context attention
- learned retention
- KV-cache efficiency

## 9. Bibliography

Çakar, Ege, and Cengiz Pehlevan. “State Space Attention: Learning Context-Dependent Memory Retention.” _arXiv_, 2026. [https://arxiv.org/abs/2611.33625](https://arxiv.org/abs/2611.33625).
