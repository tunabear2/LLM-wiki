---
type: paper
status: reference
rag_priority: medium
updated: '2027-01-02'
tags:
- wiki/paper
---

# AnnoTuneAgent: reliable local-first cell-type annotation with selective cloud escalation

## 기본 정보

- Citation key: `liAnnoTuneAgentCellAnnotation2026`
- Item type: preprint
- Authors: Z. Li, A. James, S. Li
- Source/date: bioRxiv v1, 2026-12-30
- Original: [10.64898/2026.12.29.777346](https://doi.org/10.64898/2026.12.29.777346)
- URL: [원문](https://www.biorxiv.org/content/10.64898/2026.12.29.777346v1)

## 1. 한 줄 요약

AnnoTuneAgent는 미세조정한 언어모델로 세포 군집을 주석하고, 확신이 낮으면 판정을 보류하거나 추가 모델 검토로 보낸다.

## 2. 데이터·방법과 결과

출력 라벨을 Cell Ontology 식별자로 제한하고 발현 표지 유전자 확인과 함께 사용했다. 인간·마우스의 보류 단일세포·단일핵 자료 16개에서 군집 주석을 평가했다. 분류 정확도와 함께 주석을 보류하는 비율을 봐야 적용 범위를 해석할 수 있다.

## 3. Transcriptomics·신장이식 연구와의 연결

이식 면역세포 주석에서 표준화된 라벨과 근거 유전자를 보존하고, 드문 활성화 집단이나 불확실한 주석을 병리·전사체 전문가가 검토할 수 있다.
