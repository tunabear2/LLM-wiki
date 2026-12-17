---
type: index
status: active
rag_priority: high
updated: '2026-12-17'
tags:
- wiki/index
- research/kidney-transplant
---

# Project

이식 전 장기 보존액에서 어떤 RNA를 검출할 수 있을까? 그 신호가 세포사멸과 관련이 있다면, 발현값을 그대로 쓸 때보다 foundation model 임베딩을 쓸 때 예측이 더 정확해질까?

**주제별로 먼저 읽을 논문**

- [장기 보존액](#preservation) · [신장 관류액에서 발견한 miR-218-5p](../papers/rutmanExtracellularVesiclesKidney2022.md)
- [Cell death와 RNA](#cell-death) · [내피세포 사멸과 이식 환자의 혈청 miR-423-5p](../papers/migneaultEndothelialExtracellularVesicle2025.md)
- [발현값과 임베딩](#embeddings) · [같은 분류기에서 발현값과 scGPT를 비교한 scStyling](../papers/jeongScStylingQuantileBased2026.md)

<div class="kb-project" markdown>

## 장기 보존액 { #preservation }

보존액의 **조성이 이식 결과에 미치는 영향**과 **보존 중 장기에서 나온 RNA가 담고 있는 정보**를 나눠 읽는다. 이식편 기능 지연(delayed graft function, DGF)은 이식 직후 신장이 제 기능을 회복하기까지 시간이 걸리는 상태를 말한다.

| 논문 | 시료 또는 비교 대상 | 주요 결과 |
| --- | --- | --- |
| [Ploeg 등, 1992](../papers/ploegEffectPreservationSolution1992.md) | 기증 신장 695개, 보존액 무작위 비교 | DGF 발생률은 UW군 23%, EuroCollins군 33%였다. |
| [O’Callaghan 등, 2012](../papers/ocallaghanPreservationSolutions2012.md) | 정적 냉장 보존 연구 15건 | UW와 HTK는 각각 EuroCollins보다 DGF 위험이 낮았다. UW와 HTK, UW와 Celsior 간에는 뚜렷한 차이가 없었다. |
| [Gremmels 등, 2019](../papers/gremmelsSmallRNARepertoire2019.md) | 냉장 보존 후 신장 혈관 세척액 | 소형 세포외소포(sEV)의 miRNA 패턴에 따라 초기 크레아티닌 경과가 달랐다. 다중검정 보정 후 DGF와 유의하게 연관된 개별 miRNA는 없었다. |
| [Rutman 등, 2022](../papers/rutmanExtracellularVesiclesKidney2022.md) | 이식 직전 신장 저온 기계관류액 | DGF군에서 소포 내 miR-218-5p가 높았고, 별도 기증자 18명의 시료에서도 같은 방향을 확인했다. |
| [Darden 등, 2025](../papers/dardenExosomalSmallRNA2025.md) | 간 운송 보존액 17건 | 기증자 유형과 이식 후 합병증에 따라 miRNA 패턴이 달랐다. 신장과 비교해 볼 수 있는 간이식 사례다. |

## Cell death와 RNA { #cell-death }

세포사멸을 조절하는 RNA, 사멸 과정에서 세포 밖으로 나온 RNA, 조직에서 측정한 사멸 관련 유전자의 발현은 각각 다른 정보를 준다.

| 논문 | 관찰한 RNA | 해석 |
| --- | --- | --- |
| [Yang 등, 2018](../papers/yangElevatedIntragraftExpression2018.md) | 이식 신장 조직의 BAX/BCL2 mRNA 비율과 TLR4 | 사후 기증 신장에서 급성 거부반응 시 높은 비율과 높은 TLR4 발현이 불량한 예후와 연관됐다. |
| [Lorenzen 등, 2014](../papers/lorenzenMicroRNA24Antagonism2014.md) | 신장 내피·세뇨관의 miR-24 | 허혈·재관류 손상 모델에서 세포자멸사(apoptosis)를 촉진하는 기전을 확인했다. |
| [Hardy 등, 2019](../papers/hardyApoptoticEndothelialCells2019.md) | 내피세포 유래 소포의 U1 RNA, Y RNA, Alu 반복서열 | 같은 세포에서 나와도 소포 종류에 따라 RNA 구성이 달랐다. |
| [Cappe 등, 2023](../papers/cappeSystematicCompositionalAnalysis2023.md) | 소포 안의 rRNA 메틸화 | Apoptosis, necroptosis, ferroptosis에서 공통으로 달라진 메틸화 위치를 확인했다. |
| [Migneault 등, 2025](../papers/migneaultEndothelialExtracellularVesicle2025.md) | 내피세포 유래 소포와 이식 후 혈청의 miR-423-5p | 이식 1개월 시점의 높은 농도는 이후 생검에서 높은 모세혈관 밀도와 적은 섬유화에 연결됐다. |

**시료와 시점이 해석을 바꾼다.** 관류액의 miR-218-5p는 이식 전에 관찰한 DGF 관련 후보이고, 혈청 miR-423-5p는 이미 DGF를 경험한 환자에서 추적한 회복 관련 후보다. 두 연구에서 RNA 농도가 높다는 사실만으로 사멸한 세포 수를 추정할 수는 없다.

## 발현값과 FM 임베딩 { #embeddings }

여기서 **발현값 직접 사용**은 유전자별 수치를 분류기나 회귀 모델에 넣는 방법이다. 논문에서 *raw*라고 불러도 정규화나 로그 변환을 거친 경우가 있다. **임베딩**은 사전학습한 모델이 그 발현 패턴을 벡터로 변환한 결과다.

| 비교 질문 | 논문 | 결과와 적용 범위 |
| --- | --- | --- |
| 발현값을 임베딩으로 바꾸면? | [Jeong 등, 2026](../papers/jeongScStylingQuantileBased2026.md) | 약물 반응 예측에서 입력 분포를 맞춘 뒤 평균 AUROC가 발현값 0.6522, scGPT 0.6599였다. 변환 전에는 발현값이 앞섰다. |
| 라벨이 적다면? | [Benhayon 등, 2026 · 사전공개](../papers/benhayonBenchmarkingSingleCellFoundation2026.md) | 클래스당 라벨이 있는 세포가 약 100개 이하일 때 TranscriptFormer-Sapiens가 로그 정규화 발현값보다 유리했다. 전체 라벨을 쓰면 이점이 사라졌다. |
| 희귀 세포를 찾는다면? | [Hou 등, 2026 · 사전공개](../papers/houAccessibleReproducibleDeployment2026.md) | 클래스당 한 세포로 학습할 때 희귀 세포 재현율은 UCE 0.68, scFoundation 0.65, PCA 0.61이었다. |
| 군집을 다듬는 데 쓰면? | [Noh 등, 2026](../papers/nohAnnotationFreePhenotype2026.md) | 신장 등 세 데이터셋에서 발현값으로 군집을 만들고 scGPT 공간에서 조정한 조합이 환자 표현형 분류에 가장 유리했다. |
| 발현값에 추가하면? | [Liu 등, 2026](../papers/liuLeveragingSinglecellFoundation2026.md) | 25개 암종 생존 예측에서 발현값과 임상 정보의 평균 C-index는 0.681, 여기에 scFoundation 임베딩을 더한 EGSP는 0.724였다. |
| 추가 학습 없이 쓰면? | [Kedzierska 등, 2025](../papers/kedzierskaZeroShotEvaluation2025.md) | 세포 유형 구분과 배치 통합에서 scGPT와 Geneformer가 고변이 유전자 등 간단한 방법을 일관되게 앞서지 못했다. |

</div>

!!! note "신장이식 프로젝트에 적용할 때"
    위 임베딩 연구는 주로 유전자 발현 행렬을 사용했다. **보존액의 소포 miRNA만으로 DGF를 예측할 때도 임베딩이 유리한지는 이 논문들로 확인할 수 없다.** 먼저 측정한 RNA가 모델 입력 유전자 목록에 포함되는지 확인해야 한다. 발현 데이터가 맞는 경우에는 같은 환자 분할과 임상 변수로 발현값 단독, 임베딩 단독, 두 표현의 결합을 비교한다.

[신장이식 예후 프로젝트 보고서](../reports/single-cell-fm-kidney-transplant-project-history.md) · [연구 질문](../research-questions.md) · [전체 논문 목록](../papers/index.md)
