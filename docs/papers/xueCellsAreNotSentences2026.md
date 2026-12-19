---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-19'
tags:
- wiki/paper
---

# Cells are not sentences: rank-based tokenization in single-cell foundation models limits the capture of gene regulation

## 기본 정보

- Citation key: `xueCellsAreNotSentences2026`
- Item type: preprint
- Authors: Zhengyuan Xue; Yicheng Gao; Yuhan Jia; Francesco Paolo Casale; Fabian J. Theis; Weixu Wang; Daniel Kotlarz
- DOI: 10.64898/2026.12.16.774671
- URL: [Link](https://doi.org/10.64898/2026.12.16.774671)
- Source/date: bioRxiv, 2026-12-17

## 1. 한 줄 요약

발현 순위로 토큰을 배열한 단일세포 모델은 유전자 순위의 동시 출현을 학습했으나 발현량의 공동 변동이나 조절 관계를 충분히 포착하지 못했다.

## 2. 왜 중요한가

모의 조절 네트워크에서 순위 기반 표현의 복원 성능은 무작위 수준에 가까웠다. 실제 자료에서도 ChIP-seq 연결 복원은 대규모 PCA와 비슷했고, T세포 상태 간 임베딩 유사도의 변화와 CRISPRi 효과의 변화 사이의 일치는 약했다.

## 3. 내 연구에 연결할 점

이식 생검의 면역세포에서 임베딩 유사도로 조절 관계를 추정할 때, 발현량을 보존하는 표현과 PCA를 함께 비교하고 세포 상태별 실험 근거를 확인할 수 있다.

## 4. Bibliography

Zhengyuan Xue. "Cells are not sentences: rank-based tokenization in single-cell foundation models limits the capture of gene regulation" _bioRxiv_, 2026. [10.64898/2026.12.16.774671](https://doi.org/10.64898/2026.12.16.774671).
