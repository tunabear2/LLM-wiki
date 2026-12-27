---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
---

# GWAS Analysis Paper Notes

GWAS 분석 섹션은 genotype array 또는 sequencing-derived variants에서 genotype QC, population structure correction, imputation, association testing, meta-analysis, post-GWAS interpretation으로 이어지는 흐름을 공부하기 위한 공간이다. Transplant 연구에서는 recipient/donor genotype, HLA/KIR, immune response loci, expression QTL과 rejection phenotype을 연결할 수 있다.

## 핵심 질문

- Sample QC와 SNP QC는 어떤 artifact를 제거하는가?
- Population stratification, relatedness, batch effect를 association model에서 어떻게 통제하는가?
- Imputation은 왜 필요하고, reference panel과 ancestry mismatch가 결과에 어떤 영향을 주는가?
- GWAS summary statistics를 meta-analysis, heritability, gene-set/pathway analysis로 어떻게 확장하는가?
- GWAS hit을 transcriptomics, eQTL, cell-type-specific expression과 어떻게 연결할 수 있는가?

## 공부 순서

| Paper | 초점 | 내 연구와 연결 |
| --- | --- | --- |
| [WTCCC GWAS](wtcccGWAS2007.md) | Large-scale case-control GWAS의 고전 예시 | Common disease GWAS design, multiple testing, replication 사고방식 |
| [PLINK](purcellPLINK2007.md) | Whole-genome association analysis toolset | Genotype QC, association testing, population structure workflow의 기본 도구 |
| [PCA stratification correction](pricePCA2006.md) | Principal components로 ancestry confounding 보정 | Donor/recipient ancestry, batch, cohort structure를 통제하는 기본 개념 |
| [IMPUTE2](howieIMPUTE22009.md) | Reference haplotype panel 기반 genotype imputation | Typed SNP를 더 촘촘한 variant set으로 확장해 fine mapping과 meta-analysis에 사용 |
| [METAL](willerMETAL2010.md) | GWAS summary statistics meta-analysis | 여러 cohort의 transplant phenotype GWAS를 합치는 기본 전략 |
| [LD Score regression](bulikSullivanLDSC2015.md) | Test statistic inflation에서 polygenicity와 confounding 분리 | GWAS signal 품질, heritability, genetic correlation 해석 |
| [MAGMA](deLeeuwMAGMA2015.md) | Gene/gene-set analysis of GWAS data | SNP-level result를 immune pathway, kidney cell type gene set과 연결 |
| [FELIX local-ancestry-aware association](huUnifiedFrameworkLocalAncestry2026.md) | Admixed participant를 보존하는 local-ancestry GLMM과 적응 결합 검정 | 다양한 donor·recipient ancestry의 rejection·graft-outcome GWAS 설계 후보 |
| [GWAS–single-cell integration benchmark](liBenchmarkingGWASSingleCell2026.md) | 20개 trait–cell-type mapping 방법과 CATCH 결합법 비교 | 이식 GWAS 신호를 immune·endothelial·tubular cell type에 연결할 때 power와 오탐을 함께 점검 |
| [SUSD1 renal-impairment GWAS](sanchezGeneticVariantsRisk2026.md) | 다인종 discovery·독립 replication 뒤 kidney single-cell·spatial mapping으로 pDC–interferon 축 연결 | Donor/recipient GWAS를 biopsy cell state와 연결하고 disease-context specificity를 확인하는 사례 |
| [TorchGWAS2](zhangTorchGWAS2Scalable2026.md) | 결정론적 LMM variance correction과 GPU 병렬화로 다수 phenotype association을 선형 확장 | 반복 측정·longitudinal rejection phenotype과 omics를 제한된 계산비용으로 스캔하는 후보 |
| [Cell-based polygenic risk scores](sahelijoCellBasedPolygenicRisk2026.md) | snRNA coexpression network와 PRS·drug prioritization | Rejection GWAS를 cell-state network와 예후·약물 후보로 연결하는 template |
| [MOD-scTWAS](guoMODScTWAS2026.md) | Coexpression-aware cell-type TWAS | Immune·tubular genetically regulated expression의 power와 calibration을 점검 |
| [Process-specific CAD polygenic risk](morzeDecomposingPolygenicRisk2026.md) | Variant–trait matrix의 Bayesian NMF로 여덟 biological process별 PRS 분해 | 이식 GWAS를 면역·내피·응고·fibrosis 축으로 분해하는 장기적 분석 template |
| [GEMS](xieGEMSGWASEffect2026.md) | Borzoi ATAC/RNA effect와 SHAP으로 fine-mapped variant를 cell type에 연결 | Donor·recipient GWAS hit을 immune·endothelial·tubular program과 연결하는 후보 |
| [UK Biobank phenome-wide SV map](atanurPhenomeWideStructural2026.md) | 160만 structural variant의 질환·정량·plasma-protein PheWAS | 이식 phenotype과 연결할 SV 후보·pQTL prior를 고르는 대규모 reference |
| [SUMMIT genome-wide LD scores](jeongSUMMITGenomeWideLD2026.md) | 대규모 multi-ancestry reference에서 genome-wide LD score를 빠르게 근사 | Donor·recipient ancestry가 다양한 GWAS에서 LD-score 기반 QC·heritability의 계산성과 편향을 함께 점검 |
| [RNA quantification effects on eQTL and TWAS](headQuantificationMethodAffects2026.md) | RNA-seq annotation·quantifier 선택이 eQTL, colocalization, TWAS에 전파되는 영향 | Rejection GWAS–expression 연결을 pipeline별로 재현하고 isoform·gene-length 편향을 점검 |
| [UK Biobank 490K imputation panel](wienbrandtHaplotypeReferencePanel2026.md) | 490,319 WGS haplotype을 이용한 global-population phasing·imputation | Donor·recipient ancestry별 INFO/R²와 fine-mapping 이득을 기존 panel과 비교하는 reference 후보 |
| [SwiftLD](christensenEuropeanLDProxies2026.md) | vcftools-compatible pairwise LD를 byte-identical하게 가속하고 ancestry별 proxy loss를 정량화 | Donor·recipient GWAS의 pruning·fine-mapping에서 ancestry-matched LD와 계산비용을 함께 점검 |
| [SuSiE-OUT](weinstockExcludedCausalVariants2026.md) | MAF·indel filter로 omitted causal variant가 생길 때 proxy false discovery를 줄이는 fine-mapping model | Donor·recipient GWAS–eQTL colocalization에서 rare variant·indel 제외 전후 credible set을 비교하는 근거 |
| [DEFA](kohleickDomainInformedEffector2026.md) | 서로 다른 biological-domain curation으로 GWAS effector gene을 별도 학습·비교 | Rejection locus의 eQTL·protein·druggability prior가 고르는 gene의 합의와 불일치를 보존 |
| [AlphaGenome 2](gayosoAlphaGenome2Predicts2026.md) | Cell-state-specific sequence-to-function model로 fine-mapped variant와 enhancer–gene link를 평가 | Rejection GWAS hit을 kidney·immune cell state에 연결하되 낮은 recall을 eQTL·ASE로 보완 |
| [PRS-LDmix](kooPRSLDmixAncestryMixed2026.md) | Cohort ancestry 비율로 ancestry-specific LD panel을 혼합해 combined-GWAS PRS의 LD mismatch를 완화 | Diverse donor·recipient cohort의 graft-outcome PRS를 ancestry별 calibration과 함께 검증 |
| [Ancestry-aware ALL GWAS](langieAncestryAwareALLGWAS2026.md) | 표준 GWAS, Tractor, IUT를 비교하고 독립 재현 및 single-cell eQTL 해석을 수행 | 다인종 donor·recipient GWAS 좌위의 방법별 일치와 기능 근거를 분리 |
| [Stroke PGS portability](lacazeValidatingStrokePolygenicScores2026.md) | Bangladeshi·Pakistani ancestry 20,776명에서 PGS 15개를 임상 baseline 대비 검증 | Graft-outcome PGS의 조정 HR과 ΔC-index를 ancestry별로 별도 평가 |
| [Phased MHC and HLA catalog](andradePhasedMHCVariantCatalog2026.md) | GRCh38에서 MHC 변이와 고해상도 HLA allele을 연결한 다인구집단 참조 | Rejection association에서 HLA mismatch와 주변 LD 신호를 구분하는 데 참고 |
| [MAGEPRO](akamatsuMAGEPROMultiAncestryEQTL2026.md) | 다중 ancestry cis-eQTL 가중치를 정규화 결합해 발현 예측과 TWAS를 개선 | 표본이 적은 donor·recipient ancestry의 신장 eQTL 예측을 단일 집단 모형과 비교 |
| [SynPAL](wangSynPALMissingPhenotypeGWAS2026.md) | 결측 이산·연속 표현형의 대리 예측을 보정해 GWAS likelihood에 사용 | 일부만 분자형이 측정된 코호트에서 생검 선택 및 추론 타당성 평가 |
| [TenK10K effector genes](henryTenK10KEffectorGenes2026.md) | 단일세포 eQTL과 GWAS colocalization 및 MR로 후보 유전자 우선순위화 | 이식 유전 좌위의 후보 작용 세포를 신장 생검과 대조 |
| [SVTP](huSVTPPangenomeGenotyping2026.md) | 팬게놈을 이용해 코호트 수준의 SV 유전형과 대립유전자 빈도를 추정 | SV association 전에 공여자와 수혜자의 깊이·집단별 결측을 점검 |

## 분석 체크리스트

- Sample call rate, heterozygosity, sex check, relatedness, ancestry outlier를 먼저 점검한다.
- SNP call rate, MAF, Hardy-Weinberg equilibrium, strand alignment, allele frequency mismatch를 확인한다.
- Association model에는 ancestry PCs, batch, sex, age 등 필요한 covariate를 명시한다.
- Imputed variant는 INFO/R2, dosage, allele alignment, reference panel version을 함께 기록한다.
- Post-GWAS 해석에서는 LD block, credible set, eQTL colocalization, cell-type-specific expression을 분리해서 본다.
