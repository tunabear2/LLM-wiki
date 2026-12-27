---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
---

# Bulk RNA-seq Analysis Paper Notes

Bulk RNA-seq 논문은 sample/patient-level expression을 임상 phenotype, survival, drug response, platform transfer와 연결하는 관점에서 모아둔다. 분석 기본기는 read alignment/quantification, normalization, differential expression, pathway interpretation, patient-level modeling 순서로 공부한다.

## 핵심 질문

- Bulk RNA-seq의 tissue-level mixture signal을 foundation model embedding이 raw expression보다 더 잘 요약하는가?
- scRNA-seq로 pretraining한 모델이 bulk RNA-seq downstream task로 transfer될 때 어떤 조건에서 유리하거나 무너지는가?
- Bulk, pseudobulk, microarray 사이의 scale, dynamic range, zero/low-expression 차이를 어떤 전처리로 흡수할 수 있는가?
- Kidney transplant rejection/prognosis에서는 raw gene-space, pretrained embedding, clinical covariate를 어떻게 결합해야 external validation에서 버티는가?

## 공부 순서

| Paper | 초점 | 내 연구와 연결 |
| --- | --- | --- |
| [STAR: ultrafast universal RNA-seq aligner](dobinSTARUltrafast2013.md) | Splice-aware RNA-seq read alignment | BAM 기반 QC, junction/fusion, allele-specific expression까지 확장할 때 기본 aligner |
| [kallisto: near-optimal probabilistic RNA-seq quantification](brayKallistoNearOptimal2016.md) | Pseudoalignment 기반 transcript quantification | 빠른 transcript/gene abundance 추정과 bootstrap uncertainty 이해 |
| [Salmon: fast and bias-aware transcript quantification](patroSalmonFast2017.md) | Bias-aware lightweight transcript quantification | alignment-free quantification, tximport 기반 gene-level DE workflow 후보 |
| [TMM normalization](robinsonScalingNormalization2010.md) | RNA composition bias 보정 | Bulk/pseudobulk count 비교에서 library size만으로 부족한 이유를 이해하는 핵심 |
| [DESeq2](loveDESeq2Moderated2014.md) | Negative binomial GLM, dispersion/LFC shrinkage | 소표본 rejection cohort에서 안정적인 DEG 분석 baseline |
| [voom-limma](lawVoomPrecision2014.md) | Mean-variance trend와 precision weights | 복잡한 design matrix, batch/covariate 포함 DE 분석 baseline |

## 임상/모델링 확장

| Paper | 초점 | 내 연구와 연결 |
| --- | --- | --- |
| [TxFM: Effective Biological Representation Learning by Masking Gene Expression](kenyonDeanEffectiveBiologicalRepresentation2026.md) | RNA-seq count에 맞춘 masked autoencoder와 curated corpus | Bulk/pseudobulk rejection task에서 raw expression 대비 pretrained embedding의 추가 가치를 비교하는 후보 |
| [GeneBag](liangGeneBagTrainingCell2024.md) | Single-cell pretraining 후 GTEx/TCGA bulk RNA-seq 임상 task로 확장 | Bulk biopsy RNA-seq를 unordered gene bag으로 넣어 rejection grade, survival, prognosis target을 예측하는 설계 참고 |
| [EGSP: scFoundation embeddings for survival prediction](liuLeveragingSinglecellFoundation2026.md) | TCGA bulk RNA-seq에서 scFoundation embedding, gene expression, clinical variables를 결합한 survival model | Graft survival, rejection-free survival, eGFR decline 예측에서 embedding+gene+clinical 구조를 이식 가능 |
| [COIN: bulk-single-cell drug sensitivity inference](shangguanDrugSensitivityInference2025.md) | Labeled bulk RNA-seq와 unlabeled scRNA-seq를 contrastive learning으로 연결 | Bulk rejection label을 scRNA-seq cell state score로 전이하는 bridge model 아이디어 |
| [RNA-Seq vs Microarray in Activated T Cells](zhaoComparisonRNASeqMicroarray2014.1.16..md) | RNA-seq와 microarray의 dynamic range, low-expression, isoform 차이 | Microarray/bulk RNA-seq/scRNA-seq transfer에서 platform shift를 해석하는 기본 근거 |
| [Pandora](kimPandoraBulkTranscriptomic2026.md) | 고정 bulk 임베딩과 유전자별 발현 판독을 함께 평가 | 생검의 원시 발현과 임상변수 대비 임베딩의 순증분 검증 |
| [FoundationDX](iranpourFoundationDXCancerOutcomes2026.md) | 유전자 축을 보존하는 저랭크 판독으로 외부 예후 전이 | 동일 판독부를 신규 기관과 플랫폼에서 고정해 검증 |

## 최근 방법 / Benchmark

| Paper | 초점 | 내 연구와 연결 |
| --- | --- | --- |
| [Quartet/MAQC alternative-splicing benchmark](wangBenchmarkingRNASeqAlternative2026.md) | 42개 실험실·207개 pipeline에서 isoform·splicing event 정확도와 best practice 평가 | Rejection-associated isoform 후보는 short-read discovery 뒤 long-read 또는 targeted PCR로 검증해야 한다는 기준 |
| [DECONVersation](okuDECONVersationSingleCell2026.md) | 범용 scFM으로 참조와 bulk 시료를 임베딩한 뒤 NNLS로 세포 비율 추정 | 신장 참조에 맞춘 미세조정 전후를 DWLS와 비교 |
| [UniCell Deconvolve](charytonowiczUniCellDeconvolve2023.md) | 가상 혼합물로 미리 학습해 별도 참조 없이 세포 비율 예측 | 손상된 세뇨관과 면역세포 구별 여부 확인 |
| [Multi-Foundation Model Benchmark](yeMultiFoundationModelBenchmark2026.md) | 실제 bulk 12개와 pseudobulk 30개를 다루는 공개 벤치마크 | 같은 생검에 서로 다른 참조를 적용한 결과를 짝지어 비교 |
| [cellGeometry](lauCellGeometryUltraFast2026.md) | 대규모 single-cell reference를 이용한 초고속 bulk RNA-seq deconvolution | Allograft atlas를 reference로 legacy biopsy cohort의 immune·tubular fraction을 추정하는 후보 |
| [LymphGen-Sig](tumuluruLymphGenSigIntegrating2026.md) | 294-gene expression classifier를 독립 임상시험 RNA-seq에 적용 | Locked subtype classifier와 치료효과 검증을 rejection subtype 연구에 옮기는 설계 참고 |
| [CellMAGE](ballCellMAGEDeconvolution2026.md) | 알려진 parental genotype 비율과 parental scRNA profile을 이용한 bulk deconvolution | Genetics-aware mixture 분해의 장점과 환자 cohort 적용 조건을 구분하는 사례 |
| [UCResponNet-X](topkaraogluUCResponNetXCrossPlatform2026.md) | 세 microarray cohort에서 학습하고 외부 RNA-seq로 검증한 치료반응 모델 | Legacy array와 RNA-seq 사이 normalization·external validation 설계 참고 |
| [Incremental transcriptomic value for immunotherapy response](hanIncrementalPredictiveValue2026.md) | Clinical·TMB·PD-L1 baseline 위에서 pathway와 gene-wise feature의 순증분 AUPRC 평가 | Molecular rejection score가 임상변수 위에 주는 실제 추가 가치를 검증하는 nested-model 설계 |
| [ComboBatch](nikitinBenchmarkingBulkTranscriptomic2026.md) | 88개 cohort·4개 platform의 harmonization 조합 2,234개를 87개 metric으로 비교 | Legacy array와 신규 RNA-seq를 합칠 때 FSQN·SVA와 no-correction을 외부센터에서 비교하는 기준 |
| [Real-data DTU benchmark](zhangRealDataDrivenFramework2026.md) | RBP perturbation reference와 transcript-set enrichment로 short/long-read DTU 10개 방법 평가 | Rejection-associated isoform 후보의 method·platform 의존성을 먼저 점검하는 기준 |
| [EXPRESSO](palMachineLearningFramework2026.md) | 91개 cohort에서 치료별 biologically guided LASSO를 학습하고 22개 prospective cohort에 검증 | Rejection 치료반응 모델에서 cohort-held-out feature selection과 독립 검증을 분리하는 설계 참고 |
| [FedEdgeR](songFedEdgeRFederatedPrivacy2026.md) | SMPC로 edgeR의 IRLS·dispersion·LRT를 연합화한 privacy-preserving DE | 기관별 환자 count를 반출하지 않고 다기관 rejection DEG를 pooled 분석에 가깝게 추정하는 후보 |
| [DeOPUS](nguyenDeOPUSCellularDeconvolution2026.md) | Power transform·hierarchical shrinkage 기반 reference deconvolution | Kidney atlas를 reference로 bulk biopsy의 면역·실질세포 조성을 추정하는 비교 후보 |
| [MAJEC](limMAJECUnifiedQuantification2026.md) | Gene·isoform·TE를 한 번에 정량하는 EM 방법 | Rejection-associated transposable-element와 isoform signal을 같은 BAM에서 점검 |
| [GGE](yankovitzGGETranscriptomeMetaLearning2026.md) | 제한된 label을 위한 bulk transcriptome meta-learning | 소규모 이식 cohort에서 center/platform-held-out few-shot 분류를 시험 |
| [scStable](jiangScStableAssessing2026.md) | Bulk에서 배운 표본 간 변이를 한 scRNA reference에 주입하는 stability stress test | Matched bulk biopsy가 있을 때 rejection-associated single-cell DEG·cluster의 donor 간 안정성을 점검 |
| [Long-read transcript normalization benchmark](paniaguaSystematicEvaluationTranscript2026.md) | PacBio·ONT의 길이 편향에 따라 quantifier와 normalization 조합을 비교 | Biopsy long-read isoform 정량에서 platform별 TPM/CQN/EDASeq 적용을 분리하고 short-read와 교차검증 |
| [Renal-cancer methylation-subtype classifier](jeanneretDNAMethylationSubtypes2026.md) | Bulk transcriptome의 9개 유전자 비율로 DNA-methylation subtype과 치료반응을 추정 | Biopsy의 잠재 분자상태를 작은 ratio signature로 압축할 수 있지만 이식 cohort 외부검증이 먼저 필요 |
| [GLORB](callahanGLORBRobustBayesian2026.md) | 전사체 전반의 global shift를 허용하는 강건 Bayesian differential-expression 모델 | 광범위한 염증·조성 변화가 있는 rejection 비교에서 표준 정규화 가정의 민감도를 점검 |
| [corrdeconv](jiangCorrdeconvCorrectsDeconvolution2026.md) | 질병 상태가 reference와 bulk 양쪽 발현에 미치는 영향을 보정하는 deconvolution | Allograft atlas 기반 세포비율 추정에서 rejection-state shift와 실제 abundance를 분리하고 조직학적 count로 검증 |
| [RNA quantification effects on eQTL and TWAS](headQuantificationMethodAffects2026.md) | Annotation·quantifier 선택이 eQTL, colocalization, TWAS 재현성에 미치는 영향 | Donor·recipient eQTL과 rejection TWAS를 서로 다른 quantification pipeline에서 sensitivity analysis하는 근거 |
| [DeSCENT](zhaoDeSCENTDeconvolutionalSingleCell2026.md) | scRNA reference로 bulk를 cell-level profile로 복원해 cancer survival model과 결합 | Kidney atlas 기반 deconvolution이 graft-outcome 예측에 주는 순증분 가치를 bulk-only와 비교하는 template |
| [Pre-transplant γδ T-cell signature](kimReproduciblePreTransplant2026.md) | 세 kidney-transplant cohort의 bulk RNA·TCR·cytometry·metabolomics에서 rejection 연관 depletion 재현 | 이식 전 baseline immune state와 longitudinal biopsy signal을 임상변수 위에서 검증하는 직접 근거 |
| [Microarray deconvolution benchmark](kamaliBenchmarkingCellType2026.md) | FACS truth microarray와 scRNA reference에서 10개 cell-composition 방법 비교 | Legacy allograft array의 cell fraction을 추정할 때 tissue-specific truth set과 전처리 민감도를 점검 |
| [DirectClean](guoDirectCleanArtifactAware2026.md) | ONT direct-cDNA chimera를 제거하면서 유효 transcript segment를 회수 | Biopsy long-read isoform·fusion 분석에서 artifact 제거와 read retention을 함께 평가하는 전처리 후보 |
| [DE-Rigor-Agent](rongDERigorAgentAssumptionAware2026.md) | Dataset diagnostic과 전문가 규칙으로 여섯 DE method의 적용 가정을 먼저 점검 | 소표본·batch-confounded allograft bulk RNA-seq에서 자동 method 선택 근거와 제외 사유를 audit |
| [SigBridgeR](yangSigBridgeRToolkit2026.md) | Bulk phenotype과 scRNA reference를 연결하는 여덟 subpopulation method의 표준 benchmark | 대규모 graft-outcome cohort를 biopsy cell state와 연결할 때 positive/negative control과 parameter sensitivity를 비교 |
| [Geometry-based RCC response signatures](chacholskiGeometryBasedGeneExpression2026.md) | Co-expression geometry로 renal-cancer 치료효과 이질성을 예측 | Rejection therapy response에서 개별 DEG보다 module geometry가 주는 순증분 가치를 trial·기관 외부검증으로 평가 |
| [RapidGLM](hungRapidGLMGenomeScale2026.md) | Count-model Newton fitting과 batched resampling으로 DESeq2·edgeR·SCEPTRE·cis-eQTL을 가속 | 반복되는 allograft DE·eQTL 분석을 줄이되 reference output·small-P calibration을 먼저 대조 |
| [Cell-type-specific expression learnability](navehCellTypeSpecificExpression2026.md) | Bulk에서 CTSE와 cell proportion 추정의 R² 상한을 유도하고 NSCLC survival에서 활용성을 비교 | Kidney-atlas deconvolution이 복원할 수 있는 cell-type signal의 ceiling과 graft-outcome 순증분을 분리해 평가 |
| [SpliceWeave](liuSpliceWeaveIsoformReconstruction2026.md) | Short·long read를 결합해 junction, intron chain, isoform 비율과 differential splicing을 분석 | 같은 allograft biopsy의 paired read에서 rejection 관련 isoform을 교차 검증 |
| [Microarray–RNA-seq batch correction benchmark](sunEvaluatingMicroarrayRNASeqBatch2026.md) | Paired expression에서 보정법 13개의 DE 오류율과 교차 플랫폼 예측을 비교 | 기존 array와 새 RNA-seq를 합칠 때 환자 중복, label 누수, 군 불균형의 영향을 확인 |
| [Baseline RNA outcome prioritization](skolnickPrioritizingPatientsBaseline2026.md) | 39개 공개 데이터셋에서 baseline RNA 순위 양끝의 outcome 농축을 평가 | 임상변수 대비 biopsy RNA의 추가 가치와 고위험 구간의 절대 사건율을 평가 |
| [GLASS](liGLASSSpliceAwareReadFiltering2026.md) | Read–splice 이벤트 그래프로 long-read 정렬을 필터링해 보수적 조립의 정밀도를 높임 | Biopsy isoform의 필터 전후 정밀도와 새 접합의 손실을 비교 |
| [scTREND](yukiScTRENDTimeResolvedHazard2026.md) | 단일세포 reference로 bulk의 세포 상태를 추정한 뒤 시간·조건별 위험을 모형화 | Bulk biopsy의 세포 상태 기반 예후를 고정계수 기준과 비교 |
| [LongBench](youLongBenchLongReadRNA2026.md) | 세 long-read RNA 프로토콜과 short-read를 짝지어 유전자·isoform 정량 및 DE를 비교 | Biopsy isoform이 RNA-seq chemistry와 depth에 따라 달라지는지 검증 |
| [Digital cytometry controlled mixtures](alonsoRuedaDigitalCytometryMixtures2026.md) | 조성이 알려진 실제 혼합물에서 분율과 후속 발현 해석 평가 | 손상 신장 세포를 참조에 넣고 뺀 뒤 조성 오차와 경로 회수율 비교 |
| [PGD](rashidPlatformGeneDivergence2026.md) | 짝지은 bulk와 pseudobulk의 유전자별 분산 분해 | 생검의 면역·기질 프로그램이 플랫폼에 얼마나 민감한지 평가 |

## 관련 Article / Report Scraps

- [Benchmarking Gene Expression Foundation Models on Bulk RNA-Seq Data](../articles/2026-05-27-bulk-rnaseq-foundation-model-benchmark.md): TCGA bulk RNA-seq task에서 single-cell foundation model과 bulk-specific model을 비교한 conference abstract 정리.

## 읽을 때 체크할 것

- 입력 단위가 sample, patient, pseudobulk, cell 중 무엇인지 구분한다.
- Count, TPM/FPKM, RMA, log1p CPM, rank token, quantile binning처럼 preprocessing이 model input과 맞는지 확인한다.
- Fold 안에서 gene selection, survival-associated gene selection, HPO가 끝나는지 확인한다.
- Bulk-to-scRNA, scRNA-to-bulk 방향을 분리해서 해석한다.
- External cohort 성능이 raw expression baseline, linear model, clinical-only model보다 실제로 나은지 본다.
