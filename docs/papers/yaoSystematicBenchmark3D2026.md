---
type: paper
status: reference
rag_priority: medium
updated: '2026-11-30'
tags:
- wiki/paper
---

# Benchmarking 3D Tissue Alignment and Registration for Spatial Omics

## 기본 정보

- Citation key: `yaoSystematicBenchmark3D2026`
- Item type: preprint
- Authors: Jiawei Yao; Julia Matthias; Guanqun Gui; Vishnu Padmakumar; Albert Wang; Siyuan Luan; Yucheng Chen; Laurent Younes; Kristen R. Maynard; Keri Martinowich; Stephanie C. Hicks
- Source: bioRxiv v1, posted 2026-11-27
- Original: [DOI 10.64898/2026.11.23.768628](https://doi.org/10.64898/2026.11.23.768628)
- 주 카테고리: `Transcriptomics / Platform`

## 1. 한 줄 요약

Experimental·simulated spatial transcriptomics에서 15개 tissue alignment/registration 알고리즘을 pairwise, 3D reconstruction, cross-resolution, atlas-registration task로 나눠 정확도·scalability·usability를 비교한 benchmark다.

## 2. 연구 질문

Serial section과 서로 다른 donor·resolution·technology의 spatial-omics data를 정렬할 때 어떤 방법이 어떤 task에서 신뢰할 수 있는가?

## 3. 데이터와 방법

15개 알고리즘을 experimental 및 simulated spatial transcriptomics dataset에 적용했다. Spatial-domain·cell-type correspondence, spatial gene-expression similarity, computational scalability, usability를 평가했고, true coordinate를 아는 simulation에서 geometric accuracy와 reconstruction stability를 직접 측정했다.

## 4. 핵심 결과

- 모든 설정에서 가장 좋은 단일 방법은 없었고 task, resolution, tissue 특성에 따라 순위가 달라졌다.
- Pairwise alignment가 좋아도 3D reconstruction이 안정적이라는 보장은 없었다.
- 평가 metric마다 포착하는 품질 축이 달라 여러 기준을 함께 써야 했다.

## 5. 한계

Benchmark에 포함된 tissue·platform·simulation이 실제 모든 절편 변형과 병리 sample을 대변하지 않는다. 새 도구와 3D assay가 빠르게 추가되므로 현재 순위를 고정된 결론으로 볼 수 없다.

## 6. 재현 또는 활용 포인트

Pairwise 성능과 누적 3D drift를 분리하고, landmark·domain·cell type·gene-expression metric을 함께 보고한다. Section order perturbation, missing section, resolution mismatch, runtime·memory를 포함해 method selection을 task별로 한다.

## 7. Transcriptomics·신장이식 연구와의 연결

Serial allograft biopsy section에서 Banff lesion, immune niche, spatial expression을 3D로 재구성할 때 직접적인 method-selection 기준이 된다. Pairwise 정합만으로 생물학적 연속성을 주장하지 말고 histology landmark와 반복 절편에서 누적 drift를 검증해야 한다.

## 8. 관련 키워드

- spatial transcriptomics
- 3D tissue reconstruction
- image registration
- cross-platform benchmark

## 9. Bibliography

Yao, Jiawei, et al. “A Systematic Benchmark Evaluation of Algorithms for 3D Tissue Alignment and Registration with Spatial Omics.” _bioRxiv_, 2026. [https://doi.org/10.64898/2026.11.23.768628](https://doi.org/10.64898/2026.11.23.768628).
