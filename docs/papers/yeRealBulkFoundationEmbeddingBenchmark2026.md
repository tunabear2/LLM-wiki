---
type: paper
status: reference
rag_priority: medium
updated: '2027-01-02'
tags:
- wiki/paper
---

# Real-bulk benchmarks reveal limits of frozen transcriptomic foundation-model embeddings for cell-type deconvolution

## 기본 정보

- Citation key: `yeRealBulkFoundationEmbeddingBenchmark2026`
- Item type: preprint
- Authors: R. Ye, X. Liu, C. Ji, X. Zhuang, Y. Sun, Z. Liu, T. Liang, H. Fang, J. Song, S. Wu
- Source/date: Research Square v1, 2026-12-30; Europe PMC indexed 2026-12-31
- Original: [10.21203/rs.3.rs-12024091/v1](https://doi.org/10.21203/rs.3.rs-12024091/v1)
- URL: [원문](https://doi.org/10.21203/rs.3.rs-12024091/v1)

## 1. 한 줄 요약

실제 bulk RNA-seq에서 세포 비율을 추정할 때 고정 전사체 기반모델 임베딩은 고전적 분해 방법이나 단순 대조군을 앞서지 못했다.

## 2. 데이터·방법과 결과

전사체 기반모델 6종을 포함한 방법 66개를 교차 공여자 pseudobulk 30개와 독립 코호트 9개의 실제 bulk 구성 12개에서 비교했다. Pseudobulk가 실제 bulk의 정확도를 과대평가했고 방법 순위도 달랐다. 관련 [공개 벤치마크 소프트웨어 노트](yeMultiFoundationModelBenchmark2026.md)는 코드와 실험 구성을 설명한다.

## 3. Transcriptomics·신장이식 연구와의 연결

이식 생검 bulk RNA-seq에서 세포 조성을 비교할 때 pseudobulk 평가와 실측 bulk 평가를 분리하고, 동일 참조의 고전적 분해와 무작위 가중치 대조군을 함께 확인할 수 있다.
