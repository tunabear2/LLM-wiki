---
type: paper
status: reference
rag_priority: medium
updated: '2026-11-30'
tags:
- wiki/paper
---

# HapAdapter: Adapting DNA Foundation Models to Diploid Personal Epigenomes

## 기본 정보

- Citation key: `rozowskyHapAdapterTransferLearning2026`
- Item type: preprint
- Authors: Joel Rozowsky; Adam Metrick; Jian Wang; Alexandru Onut; Jin Cui; Tong Li; Mark Gerstein
- Source: bioRxiv v1, posted 2026-11-27
- Original: [DOI 10.64898/2026.11.25.769310](https://doi.org/10.64898/2026.11.25.769310)
- 주 카테고리: `Bio AI`

## 1. 한 줄 요약

HapAdapter는 haploid reference로 학습된 DNA foundation model 위에 작은 Siamese adapter를 붙여 두 haplotype의 개인 diploid context에서 allele-specific epigenomic effect를 예측한다.

## 2. 연구 질문

DNA foundation model 전체를 개인별로 다시 학습하지 않고도 phased diploid genome의 allele-specific regulatory signal을 이용할 수 있는가?

## 3. 데이터와 방법

Pretrained backbone의 두 haplotype representation을 Siamese network로 결합하는 transfer-learning protocol을 제안했다. DNABERT-2와 AlphaGenome backbone 위에서 아홉 assay의 allele-specific effect prediction head를 학습했다.

## 4. 핵심 결과

- DNABERT-2의 allele-specific discrimination은 chance를 넘는 AUROC 기준 평균 130% 개선됐다고 보고했다.
- AlphaGenome에서는 같은 기준으로 평균 210% 개선됐다.
- Backbone 전체를 개인 genome마다 재학습하지 않는 lightweight adaptation 경로를 제시했다.

## 5. 한계

Preprint이며 두 backbone과 아홉 assay에서의 결과다. 다양한 ancestry, phasing error, rare variant, tissue-specific epigenome shift에서의 일반화와 calibration은 초록에서 확인되지 않는다.

## 6. 재현 또는 활용 포인트

Haplotype swap·unphased genotype·reference-only ablation을 두고 allele-specific baseline과 비교한다. 개인·ancestry·chromosome 단위 holdout과 phasing-error sensitivity를 포함하며 AUROC뿐 아니라 calibration과 effect direction을 본다.

## 7. Transcriptomics·신장이식 연구와의 연결

Donor와 recipient의 phased genome에서 immune·endothelial·tubular cell의 allele-specific regulatory effect를 예측해 eQTL·ASE·biopsy expression과 연결할 수 있다. 예측값만으로 rejection variant를 확정하지 말고 tissue-matched expression evidence로 검증해야 한다.

## 8. 관련 키워드

- DNA foundation model
- diploid genome
- allele-specific effect
- transfer learning

## 9. Bibliography

Rozowsky, Joel, et al. “HapAdapter: A Transfer Learning Protocol for DNA Foundation Models Adapted to Diploid Personal Epigenomes.” _bioRxiv_, 2026. [https://doi.org/10.64898/2026.11.25.769310](https://doi.org/10.64898/2026.11.25.769310).
