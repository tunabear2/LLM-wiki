---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-13'
tags:
- wiki/paper
- paper/transcriptomics-platform
- paper/scrna-seq
---

# Flex-M enables sample-multiplexed single-cell RNA and ATAC profiling

## 기본 정보

- Citation key: `jeonFlexMMultiplexMultiome2026`
- Item type: preprint
- Authors: M. C. Jeon, K. Park, K. J. Na, Y. T. Kim, J.-I. Kim, J. Choi
- Source: bioRxiv preprint v1, 2026-12-11
- Original: [10.64898/2026.12.09.772781](https://doi.org/10.64898/2026.12.09.772781)
- 주 카테고리: `Transcriptomics / Platform`
- 관련 카테고리: `scRNA-seq`

## 1. 한 줄 요약

Probe 기반 RNA 측정과 접근성 측정을 같은 single-cell assay에 넣고 여러 donor를 multiplexing한 방법이다.

## 2. 연구 질문

여러 샘플의 RNA와 chromatin accessibility를 함께 측정하면서 RNA 품질을 유지하고 mixed-donor droplet을 회수할 수 있는가?

## 3. 데이터와 방법

샘플 바코드를 사용하는 접근성 측정을 GEM-X Flex v2의 probe 기반 RNA 측정에 결합했다. PBMC donor 4명에서 두 modality가 추정한 donor 일치, RNA UMI, ATAC fragment·peak 품질을 native Flex와 10x Multiome에 견줘 평가했다.

## 4. 핵심 결과

- RNA와 ATAC의 donor 배정은 99.73% 일치했다. 서로 다른 donor의 핵이 들어간 droplet을 분리해 사용 가능한 데이터가 약 5.5% 증가했다.
- RNA 중앙값은 2,823 UMI/cell로, 비교한 10x Multiome은 2,113, native Flex는 4,291이었다. ATAC fragment 수는 10x Multiome보다 적었고 Flex-M peak의 약 92%가 10x Multiome peak와 겹쳤다.

## 5. 한계

Donor 4명의 PBMC 검증이므로 조직 핵, 드문 cell type, 고정 biopsy에서의 회수와 접근성 성능은 별도 확인이 필요하다.

## 6. 재현 또는 활용 포인트

각 modality의 donor 배정과 cell type별 RNA·ATAC 품질을 따로 비교한다. 회수된 mixed-donor droplet과 singlet의 분포 차이도 본다.

## 7. Transcriptomics·신장이식 연구와의 연결

이식 환자 여러 명의 biopsy에서 면역·세뇨관 발현과 접근성을 같이 비교하는 후보 플랫폼이다. PBMC에서 얻은 배정 일치도와 UMI를 biopsy에서 같은 값으로 가정하지 않고 pilot에서 측정한다.
