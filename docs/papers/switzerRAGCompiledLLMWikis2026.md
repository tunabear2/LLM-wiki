---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
- paper/llm-transformer
---

# RAG over Compiled LLM-Wikis vs. Raw Documents: Per-Stage Failure Attribution and Cost-Scaling

## 기본 정보

- Citation key: `switzerRAGCompiledLLMWikis2026`
- Item type: preprint
- Authors: C. M. Switzer, J. P. De la Cruz Weinstein
- Source: arXiv v1, 2026-12-21
- Original: [10.48550/arXiv.2612.35420](https://arxiv.org/abs/2612.35420)
- 주 카테고리: `LLM / Transformer`
- 확인 자료: arXiv 본문

## 1. 한 줄 요약

원문과 LLM이 편집한 위키의 검색 비용과 답변 내 근거 사실의 회수율을 비교했다.

## 2. 연구 질문

위키 정리본을 검색하면 답변의 사실 회수율 또는 비용이 개선되며, 누락은 어느 단계에서 처음 발생하는가?

## 3. 데이터와 방법

EnterpriseRAG-Bench 문서 150–600개를 Claude Sonnet 4.6과 Qwen3-32B로 편집하고 동일한 파일 탐색 에이전트로 원문과 위키를 비교했다. 참조 답변을 사실 단위로 분해하고 원문, 위키 편집, 검색, 답변 생성 순으로 첫 누락 지점을 찾았다.

## 4. 핵심 결과

단일 홉 질문의 8개 비교에서 유의한 차이는 2건이었고 방향이 서로 달랐다. 다중 홉에서 사실 회수율의 유의한 차이는 관찰되지 않았다. 위키 검색의 쿼리당 토큰은 원문 검색의 약 절반이었고 위키 편집의 초기 비용은 문서 수보다 빠르게 증가했다.

## 5. 한계

합성 문서 한 종류와 다중 홉 질문 62개로 평가했다. 원문 검색의 dense retrieval, reranking과 쿼리 재작성은 시험하지 않았다.

## 6. 재현 또는 활용 포인트

같은 질문으로 원문과 위키를 질의하고 근거 문장 단위 회수율, 첫 누락 지점, 편집 및 쿼리 비용을 기록한다. 실험 코드와 로그는 기관 승인 조건으로 저자에게 요청할 수 있다.

## 7. Transcriptomics·신장이식 연구와의 연결

이식편 생존 분석의 사건 정의, 시간 기준, 외부 검증 코호트처럼 결론에 영향을 주는 사실이 위키 편집과 검색 과정에서 유지되는지 감사할 수 있다.
