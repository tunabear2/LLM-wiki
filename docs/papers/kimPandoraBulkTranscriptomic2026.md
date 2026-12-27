---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
- paper/bio-ai
- paper/bulk-rna-seq
- paper/cancer-transcriptomics
---

# Bulk Transcriptomic Foundation Modeling for Predictive Transfer and Gene-Level Interpretation

## 기본 정보

- Citation key: `kimPandoraBulkTranscriptomic2026`
- Item type: journalArticle
- Authors: J. H. Kim, S. Ha, J. Yoon, S. Yu, J. Yun 등
- Source: Advanced Science, 2026-12-20
- Original: [10.1002/advs.79354](https://doi.org/10.1002/advs.79354)
- 주 카테고리: `Bio AI`
- 관련 카테고리: `Bulk RNA-seq`, `Cancer Transcriptomics / Clinical Prediction`
- 확인 자료: 출판사 본문과 PubMed, PMID 43218852

## 1. 한 줄 요약

Pandora는 bulk RNA-seq 시료 표현을 학습하고, 그 표현을 다시 유전자별 예측 발현으로 읽는 파운데이션 모델이다.

## 2. 연구 질문

고정된 bulk 전사체 표현으로 여러 임상·분자 예측 과제를 지원하면서 표현에 담긴 유전자 수준 차이를 추적할 수 있는가?

## 3. 데이터와 방법

인간 전사체 약 100만 개와 59,536개 유전자에서 마스킹 복원, 시료 표현으로부터 발현 재구성, 같은 시료의 두 관측을 맞추는 대조 학습을 결합했다. 학습 중 입력 유전자 수를 1,024개에서 8,192개로 늘렸다. 고정 인코더로 돌연변이·암종 분류, 유전자 의존성, 약물 반응, 생존을 평가했다.

## 4. 핵심 결과

저자 벤치마크의 대다수 설정에서 비교 모델 중 가장 높은 평균 성능을 보고했다. 사전학습된 판독부가 예측한 발현을 비교했을 때 일반적인 차등발현 분석에서 상위권에 들지 않았던 후보도 나타났다.

## 5. 한계

판독부의 예측 발현으로 얻은 후보는 측정 발현과 독립적으로 검증해야 한다. 벤치마크의 평균 순위만으로 특정 임상 코호트에서의 보정이나 이식 적용 성능을 알기 어렵다.

## 6. 재현 또는 활용 포인트

같은 분할에서 고정 임베딩과 측정 발현 기준선의 성능을 비교한다. 예측 발현으로 찾은 후보의 방향을 홀드아웃 코호트의 측정값과 대조한다.

## 7. Transcriptomics·신장이식 연구와의 연결

생검 RNA로 기능 저하나 이식편 생존을 예측할 때 원시 발현·임상 공변량에 대한 순증분과 유전자별 해석의 외부 재현성을 평가할 수 있다.
