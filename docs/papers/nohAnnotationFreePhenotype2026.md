---
type: paper
status: reference
rag_priority: high
updated: '2026-12-17'
tags:
- wiki/paper
- research/single-cell-foundation-model
---

# Annotation-free phenotype prediction using knowledge-augmented clustering from single-cell RNA sequencing data

scCap은 유전자 발현값으로 만든 세포 군집을 scGPT 임베딩 공간에서 다시 나눠 합치는 방식으로 환자의 질환 유형을 예측한다.

## 기본 정보

- Janghyun Noh, Yoobin Shin, Min Kim, Minsik Oh · _Briefings in Bioinformatics, 2026, 27(4), bbag395_
- [DOI 10.1093/bib/bbag395](https://doi.org/10.1093/bib/bbag395) · [PubMed 42476548](https://pubmed.ncbi.nlm.nih.gov/42476548/)
- Citation key: `nohAnnotationFreePhenotype2026`

## 두 표현을 비교한 방법

[그림 2a](https://pmc.ncbi.nlm.nih.gov/articles/PMC13384651/#f2)에서 초기 군집화와 후속 조정에 어느 표현을 쓰는지 바꿔 네 가지 조합을 비교했다. 논문의 *Raw*도 정규화와 로그 변환을 거쳤고, 기본 초기 군집화에는 주성분 50개를 사용했다.

| 초기 군집화 | 군집 조정 | 비교 의미 |
| --- | --- | --- |
| 발현값 | 발현값 | 두 단계에서 발현 정보만 사용 |
| **발현값** | **scGPT** | 저자들이 세 데이터셋에서 가장 좋은 AUROC를 보고한 조합 |
| scGPT | 발현값 | 두 표현의 사용 순서를 바꾼 대조군 |
| scGPT | scGPT | 두 단계에서 임베딩을 사용 |

발현 차이로 세밀하게 만든 초기 군집을 사전학습 모델이 학습한 유사도에 따라 조정하면 환자 분류에 유용한 세포 집단을 찾을 수 있다는 해석이다.

## 신장 자료에서의 결과

신장 자료는 대조군 26명, 만성 신장병 37명, 급성 신부전 14명으로 총 77명, 세포 225,177개였다. 연구진은 COVID-19와 심근병증 자료도 평가했다. [표 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13384651/#TB2)에서 신장 자료의 **전체 scCap 모델**은 평균 AUROC 0.94 ± 0.02였다. 이 값에는 군집 조정과 환자 분류 등 전체 과정의 효과가 포함된다.

## 프로젝트에서의 해석

각 데이터셋 내부에서 반복 중첩 교차검증을 수행했다. 이식 거부반응이나 이식편 생존을 외부 병원에서 예측할 때도 같은 성능을 얻을 수 있는지는 별개의 질문이다.

[신장 데이터 컬렉션](https://cellxgene.cziscience.com/collections/0f528c8a-a25c-4840-8fa3-d156fa11086f) · [scCap 코드](https://github.com/mjuailab/scCap)

## 관련 문서

[Project · 발현값과 foundation model 임베딩](../project/index.md#embeddings) · [신장이식 예후 프로젝트](../reports/single-cell-fm-kidney-transplant-project-history.md)
