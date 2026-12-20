---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-20'
tags:
- wiki/paper
- paper/llm-transformer
---

# A Compiler for Position-independent KV Cache Reuse

## 기본 정보

- Citation key: `hernandezCanoSpanCompilerKVCache2026`
- Item type: preprint
- Authors: L. Hernandez Cano, J. LoRocco, H. Strobelt, A. Solar-Lezama, N. Fulton
- Source: arXiv preprint v1, 2026-12-17
- Original: [arXiv:2612.28635](https://arxiv.org/abs/2612.28635)
- 주 카테고리: `LLM / Transformer`

## 1. 한 줄 요약

프롬프트 중간의 텍스트 구간도 재사용할 수 있는 런타임을 대상으로, LLM 호출 프로그램을 다시 써 KV 캐시의 최대 메모리를 줄인다.

## 2. 연구 질문

여러 LLM 호출이 같은 문서 구간을 공유할 때, 캐시 보관·해제와 호출 순서를 컴파일러가 최적화할 수 있는가?

## 3. 데이터와 방법

Python 부분집합을 SpanIR로 변환하고 기호 실행으로 메모리와 계산량의 상한을 구한다. 런타임 입력의 크기가 알려지면 의미 보존 변환을 탐색한다. 기존 제품군·라이브러리의 프로그램 111개를 세 캐시 런타임에서 비교했다.

## 4. 핵심 결과

- 메모리 최적화에서 동일 런타임의 원래 프로그램 대비 최대 장치 메모리가 기하평균 27% 감소했고, 실행 시간은 1.25배였다.
- 지연 시간 최적화의 실행 시간 비율은 0.96이었다. 의미 보존과 자원 상한에 대한 이론 결과를 Lean 4에서 검증했다.

## 5. 한계

이론은 위치 독립 캐시의 이상적 의미론을 가정한다. 실제 런타임의 오버헤드와 프롬프트 분할에 따른 응답 길이 변화는 이 가정으로 설명하기 어렵다.

## 6. 재현 또는 활용 포인트

동일한 런타임에서 원본과 변환본의 최대 GPU 메모리, 지연 시간, 출력 길이를 함께 기록한다. 기존 prefix cache 대비 이득도 별도로 확인한다.

## 7. Transcriptomics·신장이식 연구와의 연결

여러 이식 논문에서 같은 참고 문단을 공유하는 문헌 요약 워크플로에서 메모리와 처리 시간의 절충점을 비교할 수 있다.
