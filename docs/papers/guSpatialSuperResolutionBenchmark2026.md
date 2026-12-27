---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
- paper/transcriptomics-platform
---

# Systematic evaluation of super-resolution methods in spatial transcriptomics

## 기본 정보

- Citation key: `guSpatialSuperResolutionBenchmark2026`
- Item type: journalArticle
- Authors: T. Gu, X. Yang, Y. Yan, Q. Zou, C. Sun 등
- Source: Nature Methods, 2026-12-21
- Original: [10.1038/s41592-026-03396-0](https://doi.org/10.1038/s41592-026-03396-0)
- 주 카테고리: `Transcriptomics / Platform`
- 확인 자료: 출판사 초록, 그림 및 등록 프로토콜, PubMed PMID 43224068

## 1. 한 줄 요약

고해상도 공간 전사체 자료를 기준으로 저해상도 발현과 조직 이미지에서 고해상도 발현을 추정하는 방법을 비교했다.

## 2. 연구 질문

측정 구역, spot 배치, 전사체 검출 손실과 조직 종류에 따라 초해상도 예측이 얼마나 달라지는가?

## 3. 데이터와 방법

3개 플랫폼의 고해상도 데이터셋 13개에서 저해상도 입력을 모의 생성했다. 사전 등록한 비교에서 5개 방법의 발현 정확도, 공간 구조, 확장성과 사용성을 평가했다. 측정 영역 안, 측정 영역 밖, 인접 절편을 구분했다.

## 4. 핵심 결과

예측 성능은 유전자 발현량과 공간 변이, 측정 구역의 크기와 위치에 따라 달랐다. 입력 spot을 작게 배치해 해상도를 높여도 spot당 전사체 수가 줄면 성능이 일정하게 개선되지 않았다.

## 5. 한계

저해상도 입력을 고해상도 자료에서 모의 생성했다. 실제 플랫폼 간 화학적 편향과 조직 준비 차이는 이 평가와 별도로 검증해야 한다.

## 6. 재현 또는 활용 포인트

[등록 프로토콜](https://doi.org/10.6084/m9.figshare.28946264)을 기준으로 측정 영역 안, 영역 밖, 인접 절편 평가를 분리하고 유전자별 정확도와 공간 구조 지표를 함께 보고한다.

## 7. Transcriptomics·신장이식 연구와의 연결

이식 생검의 국소 염증과 섬유화 영역을 추정할 때, 실제 고해상도 측정으로 남겨 둔 구역과 인접 절편을 활용해 오차를 사전 평가할 수 있다.
