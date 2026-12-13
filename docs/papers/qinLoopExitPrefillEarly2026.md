---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-13'
tags:
- wiki/paper
- paper/llm-transformer
---

# LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers

## 기본 정보

- Citation key: `qinLoopExitPrefillEarly2026`
- Item type: preprint
- Authors: Jiayu Qin, Shipeng Bai, You Wu 외
- Source: arXiv preprint v1, 2026-12-10
- Original: [arXiv:2612.17080](https://arxiv.org/abs/2612.17080)
- 주 카테고리: `LLM / Transformer`

## 1. 한 줄 요약

반복형 Transformer의 prefill을 중간에서 줄이고 KV cache를 공유해, decoding의 반복 깊이를 유지하면서 긴 prompt 처리 비용을 낮췄다.

## 2. 연구 질문

Prelude–Core–Coda 구조와 파라미터 수를 유지하면서 첫 토큰까지의 지연과 persistent KV 메모리를 줄일 수 있는가?

## 3. 데이터와 방법

Prefill 후반 Core에는 prompt 끝의 고정 길이 window만 통과시킨다. 이 토큰들은 중간 반복의 공유 KV와 window 안의 토큰에 attention을 적용한다. Coda는 마지막 prompt 위치만 처리하고, decoding은 전체 반복을 수행한다. 144M–770M dense 모델과 51B KDA·69B MLA MoE를 평가했다.

## 4. 핵심 결과

- Dense 모델의 decoding perplexity는 표준 반복형 모델보다 1.1–1.4% 낮았다. 기존 checkpoint 전환에는 원래 학습량의 2–10%에 해당하는 추가 토큰을 사용했다.
- 128K prompt의 첫 토큰 도달은 GPU 실측에서 1.92–1.98배 빨랐고, 같은 batch 크기에서 decoding 성능은 대체로 비슷했다.

## 5. 한계

모든 prompt를 같은 반복 지점에서 조기 종료한다. 추론 지연 수치는 지정된 모델·GPU 설정에서 측정했으며 임상 문서나 생물학적 서열에서의 정확도는 평가하지 않았다.

## 6. 재현 또는 활용 포인트

같은 checkpoint와 GPU 메모리 예산에서 prompt 길이별 첫 토큰 지연, decoding 속도, 동시 요청 수를 기록한다. Prompt 앞부분의 근거를 찾는 성능도 별도로 비교한다.

## 7. Transcriptomics·신장이식 연구와의 연결

여러 이식센터의 장기 추적 기록과 biopsy 보고서를 함께 읽는 모델에서 prefill 비용을 줄일 수 있는 구조다. 오래된 rejection episode와 드문 검사 결과의 근거 회수율을 별도로 측정할 수 있다.
