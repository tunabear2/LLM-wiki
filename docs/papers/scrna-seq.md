---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
---

# scRNA-seq Analysis Paper Notes

scRNA-seq 논문은 cell-level expression, cell-state representation, batch/platform integration, multimodal analysis, foundation model transfer를 중심으로 모아둔다. Kidney transplant biopsy에서는 cell type annotation 자체보다 rejection-associated cell state를 patient-level outcome과 어떻게 연결할지가 핵심이다.

## 핵심 질문

- Cell-level representation이 donor, protocol, tissue, disease-state batch effect를 넘어 재사용 가능한가?
- scRNA-seq foundation model embedding이 DEG, pathway score, pseudobulk baseline보다 어떤 정보를 더 주는가?
- Cell-level prediction을 patient-level rejection/prognosis로 올릴 때 어떤 pooling이 안정적인가?
- Bulk/microarray label을 scRNA-seq cell state로 전이할 때 cell type identity와 phenotype signal을 동시에 보존할 수 있는가?

## 공부 순서

| Paper | 초점 | 내 연구와 연결 |
| --- | --- | --- |
| [Smart-seq2](picelliSmartSeq2Sensitive2013.md) | Full-length single-cell transcriptome profiling | Plate/full-length protocol과 droplet UMI data의 차이를 이해하는 배경 |
| [Drop-seq](macoskoDropSeq2015.md) | Droplet barcode 기반 high-throughput scRNA-seq | 10x류 biopsy atlas의 dropout, doublet, capture bias 해석 |
| [Scanpy](wolfSCANPY2018.md) | Python single-cell analysis toolkit | QC, normalization, clustering, marker detection, AnnData workflow |
| [scran deconvolution normalization](lunPoolingNormalizeSingleCell2016.md) | Pooling/deconvolution 기반 size factor estimation | Sparse single-cell count에서 library-size normalization의 한계 이해 |
| [Seurat anchor-based integration](stuartComprehensiveIntegration2019.md) | Cross-dataset/cross-modality anchor integration | 여러 scRNA-seq cohort를 합치거나 reference mapping할 때 기본 논문 |
| [scVI](lopezDeepGenerativeSingleCell2018.md) | Deep generative model for noisy single-cell counts | Batch correction, latent variable baseline, uncertainty-aware representation |
| [Harmony](korsunskyHarmony2019.md) | Fast embedding-level batch integration | Cross-donor/cross-cohort correction baseline |
| [Seurat WNN multimodal integration](haoIntegratedMultimodalSingleCell2021.md) | RNA, protein, chromatin 등 multimodal weighted-nearest neighbor | CITE-seq/spatial/scATAC를 biopsy state 해석에 연결하는 배경 |

## Foundation Model / Representation

| Paper | 초점 | 내 연구와 연결 |
| --- | --- | --- |
| [Single-cell Foundation Models](single-cell-foundation-models.md) | scRNA-seq foundation model 전체 지도 | scGPT, Geneformer, scFoundation, CellPLM 계열을 비교하는 출발점 |
| [Geneformer](theodorisTransferLearningNetwork2023.md) | Rank-based gene token과 network biology transfer | Rejection marker gene prioritization, perturbation hypothesis 생성 후보 |
| [scGPT](cuiScGPTFoundation2024.md) | Generative pretrained transformer for single-cell multi-omics | Kidney biopsy scRNA-seq annotation, integration, rejection embedding baseline |
| [scFoundation](haoLargeScaleFoundation2024.md) | Large-scale single-cell transcriptomics foundation model | Bulk/pseudobulk biopsy embedding과 survival/rejection prediction 후보 |
| [scBERT](yangScBERTLargeScale2022.md) | BERT-style pretraining for cell type annotation | Early scRNA language model baseline |
| [CellPLM](wenCellPLMPretraining2023.md) | Cell-cell relation까지 고려하는 pretrained model | Patient/sample context를 반영하는 cell representation 아이디어 |
| [UCE](rosenUniversalCellEmbeddings2023.md) | Universal cell embeddings | Cross-species/cross-tissue embedding reference |
| [Nicheformer](tejadaLapuertaNicheformer2025.md) | Single-cell and spatial omics foundation model | Spatial biopsy와 scRNA-seq 연결 후보 |
| [TranscriptFormer](pearceTranscriptFormer2025.md) | Cross-species cell atlas generative model | Cell atlas-scale generalization 참고 |
| [SIGnature](goldScoringGeneImportance2026.md) | Single-cell foundation model attribution으로 gene importance scoring | Rejection-associated cell state에서 DEG를 넘어 context-specific gene 후보 탐색 |
| [Causal circuit tracing](kendiukhovCausalCircuitTracing2026.md) | scFM 내부 feature/circuit 해석과 한계 | scFM attribution 결과를 causal claim으로 과해석하지 않는 기준 |
| [Bayesian HPO for scGPT fine-tuning](tayBayesianHyperparameterOptimization2026.md) | scGPT fine-tuning hyperparameter optimization | Fold 내부 HPO와 external validation 분리 설계 |
| [Learnability of single-cell LLMs](yanEvaluatingLearnabilitySingleCell2026.md) | Task별 scFM learnability 평가 | Annotation, perturbation, prognosis task를 따로 baseline 비교해야 한다는 근거 |
| [HEIMDALL](haberHEIMDALLDisentanglingTokenizer2026.md) | Tokenizer design과 transfer robustness | Gene tokenization/normalization ablation 후보 |
| [USHER](pratapaUSHERGuidingFoundation2025.md) | OOD embedding drift correction | scRNA-seq, spatial, Xenium 등 platform drift 보정 아이디어 |

## Platform / Analysis Methods

| Paper | 초점 | 내 연구와 연결 |
| --- | --- | --- |
| [Smart-seq2](picelliSmartSeq2Sensitive2013.md) | Full-length single-cell transcriptome profiling | Full-length protocol과 droplet UMI data 차이를 이해하는 배경 |
| [Drop-seq](macoskoDropSeq2015.md) | Droplet-based high-throughput scRNA-seq | 10x류 biopsy atlas의 dropout, doublet, capture bias 해석 |
| [Scanpy](wolfSCANPY2018.md) | Python single-cell analysis toolkit | QC, normalization, clustering, marker detection, scVI/scGPT 연동 |
| [scVI](lopezDeepGenerativeSingleCell2018.md) | Deep generative model for single-cell transcriptomics | Batch correction, latent variable baseline |
| [Harmony](korsunskyHarmony2019.md) | Single-cell batch integration | Cross-donor/cross-cohort embedding correction baseline |
| [CITE-seq](stoeckiusCITESeq2017.md) | Single-cell RNA + surface protein measurement | Transcriptome만으로 부족한 immune phenotype 보완 |
| [Seurat spatial reconstruction](satijaSpatialReconstruction2015.md) | Single-cell expression과 spatial pattern 연결 | scRNA-seq cell state를 tissue context로 해석하는 배경 |
| [Spatial transcriptomics](stahlSpatialTranscriptomics2016.md) | Tissue section gene expression mapping | Rejection lesion 위치와 cell state를 연결하는 후속 축 |
| [scDiagnostics](christidisScDiagnosticsSystematic2026.md) | Reference–query mismatch와 label-transfer anomaly 진단 | 정상 신장 reference가 activated·희귀 rejection state를 잘못 강제 배정하는지 점검 |
| [Ambient-RNA decontamination benchmark](cargnelliBenchmarkingComputationalDecontamination2026.md) | 7개 정제법의 오염 제거·endogenous signal 보존·downstream 영향 비교 | 염증·괴사가 많은 biopsy에서 ambient immune/tubular RNA 교정법 선택 |
| [IRIS signaling-history inference](hutchinsReconstructingSignalingHistories2026.md) | Perturbation atlas에서 배운 신호반응을 in-vivo single-cell atlas로 전이 | 현재 pathway activity와 과거 cytokine exposure를 구분하는 분석 후보 |
| [DiffusionOT](liuLearningStochasticDynamics2026.md) | 여러 시점 snapshot에서 stochastic trajectory와 cell-fate landscape 추론 | 치료 전후 rejection cell-state 전이와 in-silico perturbation 가설 생성 후보 |
| [GWAS–single-cell integration benchmark](liBenchmarkingGWASSingleCell2026.md) | 20개 trait–cell-type mapping 방법과 CATCH 결합법 비교 | Donor·recipient GWAS 신호를 rejection 관련 세포 유형에 연결하는 방법 선택 기준 |
| [scHPGT](chengRegulatoryPriorGuidedAttention2026.md) | Regulatory-prior-guided attention으로 unpaired scRNA–scATAC를 통합하고 unmatched state의 과도한 alignment 억제 | Rejection-specific immune·tubular state를 보존하는 multiome integration 후보 |
| [Gravlax](patroGravlaxAnnotationIndependent2026.md) | Annotation-independent molecule relation을 compact archive로 보존해 빠른 재정량·novel-splice query 지원 | 장기 kidney atlas를 annotation 갱신 때마다 raw alignment부터 다시 처리하지 않는 provenance 전략 |
| [Real-data DTU benchmark](zhangRealDataDrivenFramework2026.md) | Short/long-read single-cell을 포함한 DTU method 10종의 biological-reference 평가 | Cell-state별 isoform signal을 method artifact와 분리하는 기준 |
| [CellDot](chenCellDotAccurateScalable2026.md) | Imaging-ST molecule을 유지·이웃 재배정·background 제거하는 optimal-transport decontamination | Biopsy에서 tubular–immune spillover와 가짜 cell–cell communication을 줄이는 후보 |
| [GLM-Prior](skokGibbsGLMPriorGenomic2026.md) | Genomic language model로 TF–gene sequence prior를 만든 뒤 expression 기반 GRN에 결합 | Matched ATAC이 없는 biopsy에서 cell-state별 조절망 prior를 만들고 외부 검증하는 후보 |
| [Tumor-cell MHC-II program](bellmuntTumorCellMHCII2026.md) | sc/snRNA로 malignant-cell 신호를 분리하고 ATAC·IFN-γ 실험 및 임상 cohort로 검증 | Graft parenchyma와 infiltrating immune-cell MHC-II 신호를 분리하는 설계 참고 |
| [PeakATail](tabatPeakATailPrecision2026.md) | Poly(A)-tail evidence와 calibrated test를 결합한 precision-first single-cell APA 분석 | Immune·tubular cell별 alternative polyadenylation을 보수적으로 탐색하는 후보 |
| [Temporal kidney-allograft profiling](makDonorRecipientImmune2026.md) | 생체·사체 공여신과 DGF 전후 allograft의 donor/recipient immune program 비교 | 신장이식 초기 injury와 rejection-risk cell state를 직접 연결하는 핵심 참고 |
| [CHART-seq](zhangCHARTSeqFullLength2026.md) | 조기 pooling을 지원하는 저비용 full-length plate scRNA-seq | Biopsy cell의 gene program과 isoform 변화를 같은 assay에서 추적하는 플랫폼 후보 |
| [scTAPAS](kockelberghScTAPASDonorGenotypes2026.md) | scRNA-seq에서 donor genotype을 복원해 eQTL·HLA–TCR 분석 | Array가 없는 이식 cohort에서 genotype–cell-state 연결을 검토 |
| [MOD-scTWAS](guoMODScTWAS2026.md) | Coexpression-aware single-cell TWAS | Rejection GWAS를 immune·tubular cell eQTL와 연결하는 후보 |
| [scStable](jiangScStableAssessing2026.md) | Bulk-derived between-sample variation을 이용한 합성 replicate와 stability 평가 | 적은 donor의 allograft scRNA-seq에서 cluster·DEG·parameter 선택의 견고성을 stress-test |
| [Double-dipping in scRNA-seq phenotype testing](sanchezDoubleDippingTesting2026.md) | 같은 expression으로 clustering과 phenotype DE를 할 때의 post-selection FDR | Rejection-driven cluster 안의 DEG를 donor-level pseudobulk·imbalance 진단으로 재검증 |
| [STEER-seq](miglioriSTEERSeqRecombinase2026.md) | 정의된 locus의 single-copy ORF와 joint RNA–ATAC perturbation readout | Rejection TF 후보의 sufficiency와 chromatin response를 기능적으로 검증하는 플랫폼 후보 |
| [10X versus Parse benchmark](caskeyUnifiedComparison10X2026.md) | Droplet·split-pool 간 nuclear RNA, GC, contamination bias 비교 | Platform-balanced donor split과 within-platform replication을 설계하는 근거 |
| [cit_gsa](falletCitGsaGeneSet2026.md) | 다조건·연속변수와 covariate를 지원하는 one-step self-contained gene-set DE | Rejection pathway를 cell type·treatment로 보정하되 donor-level 추론을 별도로 검증 |
| [PETRO](sunPETRORobustPerturbSeq2026.md) | 여러 guide의 합의를 이용해 off-target·비효율 guide에 강건한 Perturb-seq 효과를 추정 | Rejection 후보 유전자 perturbation을 guide 품질과 분리하되 donor·batch 수준의 반복 검증이 필요 |
| [3′/5′ protocol-bias benchmark](shydlouskayaCharacterizingProtocolBias2026.md) | Matched sample에서 10x 3′·5′ chemistry 편향과 11개 보정법을 비교 | 서로 다른 chemistry의 kidney biopsy cohort를 통합할 때 protocol signal과 질병 state 보존을 함께 점검 |
| [Cross-donor classification evaluation](chenEvaluationDesignShapes2026.md) | Random-cell split과 donor-held-out split의 일반화 추정 차이 | Allograft cell annotation·phenotype model을 donor 단위로 분리해 leakage를 차단하는 기준 |
| [JuloVelo](tungIdentificationGeneKinetics2026.md) | Gene-kinetics pattern과 multiome accessibility로 RNA velocity를 안정화 | Injury–recovery·rejection cell-state 전이를 추정하되 임상 시간과 별도 검증하는 후보 |
| [Spatial deconvolution cell-type mismatch](mahamuneSystematicEvaluationRobustness2026.md) | Reference에 누락된 cell type이 여덟 deconvolution method에 미치는 영향 | 정상 신장 reference가 rejection-specific state를 기존 type으로 흡수하는지 stress-test하는 기준 |
| [DeSCENT](zhaoDeSCENTDeconvolutionalSingleCell2026.md) | scRNA reference로 bulk cohort의 cellular expression을 복원해 survival과 연결 | Kidney atlas의 cell-state 정보를 대규모 bulk allograft outcome cohort로 확장하는 방법론 template |
| [Differential-composition benchmark](wuBenchmarkingStatisticalMethods2026.md) | 12개 donor-level cell-composition test의 FDR·power 비교 | Rejection-associated 세포비율 차이를 donor 단위로 검정하고 false discovery inflation을 점검하는 기준 |
| [Live D-seq](reynoldsLiveDropletSingleCell2026.md) | 살아 있는 동일 cell lineage의 RNA를 반복 sampling하는 droplet platform | Ex-vivo immune·tubular drug response를 시간에 따라 추적하되 sampling stress와 sensitivity를 검증하는 후보 |
| [SigBridgeR](yangSigBridgeRToolkit2026.md) | Bulk phenotype과 scRNA cell state를 연결하는 8개 방법의 표준화·benchmark | Rejection·graft-failure outcome과 연관된 세포상태를 찾을 때 reference mismatch와 donor split을 점검 |
| [ProClust](qianProClustStatisticalSignificance2026.md) | Projection 기반 p-value로 overcluster를 검정하고 지지되지 않는 cluster를 병합 | 작은 rejection-associated cluster가 분해 artifact인지 donor-aware null에서 검증하는 보조 도구 |
| [PIANO](wangPIANOGenerativeModeling2026.md) | Covariate-aware 생성모형으로 single-cell·spatial data를 1억 cell까지 통합 | 기관·platform이 다른 kidney atlas를 통합하면서 rejection state 보존을 center holdout으로 확인하는 후보 |
| [Single-cell mRNA–tRNA sequencing](kidaSingleCellTransferRNA2026.md) | 같은 세포에서 mRNA·tRNA와 선택적으로 protein을 함께 측정 | Immune·tubular stress의 transcript–translation 불일치를 측정하는 새 readout 후보 |
| [Single-nucleus long-read kidney RNA-seq](odaSingleNucleusLongRead2026.md) | Healthy·ischemic kidney에서 nucleus-level isoform usage를 long read로 비교 | 냉동 allograft biopsy의 injury·rejection isoform을 cell type별로 검증하는 직접 설계 참고 |
| [Replicate-library noise floor](razaReplicateLibrariesNoise2026.md) | Condition contrast를 same-condition library 거리와 library-level permutation으로 검정 | 환자·library를 실험 단위로 두어 cell 수가 만든 rejection-state pseudoreplication을 차단 |
| [AlphaGenome 2](gayosoAlphaGenome2Predicts2026.md) | Single-cell atlas condition으로 1-Mb DNA의 regulatory activity와 variant effect를 예측 | Rejection GWAS 변이를 immune·endothelial·tubular state별 enhancer–gene link와 교차 검증 |
| [FULL-seq](wangFULLSeqIsoformSpecific2026.md) | 같은 세포에서 full-length RNA와 chromatin accessibility를 공동 측정 | Biopsy cell state의 promoter·alternative-first-exon 변화가 gene-level 분석에서 가려지는지 확인 |
| [LIFE-seq](wangLIFESeqLongitudinalSpatial2026.md) | Living tissue의 RNA를 반복 sampling하는 longitudinal spatial platform | 같은 조직의 injury–rejection–response를 추적하되 sampling-induced inflammation을 sham으로 검증 |
| [Robust single-cell analysis by donor subsampling](rahmaniRobustSingleCell2026.md) | 개인 subsampling으로 DE·composition·representation의 cross-cohort 재현성을 우선 | Rejection cell state가 특정 환자 구성에 의존하지 않는지 donor·center 층화 반복으로 점검 |
| [3D spatial-omics alignment benchmark](yaoSystematicBenchmark3D2026.md) | 15개 정합법의 pairwise·3D reconstruction·cross-resolution 성능 비교 | Serial allograft section의 누적 drift를 histology landmark와 여러 metric으로 검증 |
| [MAMBA](dingManifoldBatchIntegration2026.md) | Batch 간 affinity와 diffusion embedding으로 PBMC·pancreas를 정렬 | 여러 기관의 atlas를 맞추면서 rejection 특이 cell state가 남는지 확인 |
| [RiGHoR](chatterjeeRiGHoRPseudobulk2026.md) | 순위 회귀로 donor-level pseudobulk의 이분산과 이상치에 대응 | Biopsy 간 회수 세포 수가 다를 때 cell-type별 DEG를 교차 확인 |
| [Flex-M](jeonFlexMMultiplexMultiome2026.md) | Donor multiplexing으로 RNA와 chromatin accessibility를 측정하고 mixed-donor droplet을 분리 | 여러 이식 환자 biopsy의 multiome 비교 전 modality별 donor assignment를 점검 |
| [Ancestry-aware ALL GWAS](langieAncestryAwareALLGWAS2026.md) | Local-ancestry 검정과 독립 재현 뒤 single-cell eQTL을 colocalization에 사용 | Donor·recipient GWAS 좌위를 kidney·immune cell type에 연결하는 사례 |
| [scVarSim](wangScVarSimNucleotideSimulation2026.md) | 염기 수준 정답을 포함한 scRNA-seq 모의 read로 변이·RNA editing 검출을 비교 | Donor·recipient allele 구분에서 depth와 editing에 따른 오탐을 분리 |
| [scTREND](yukiScTRENDTimeResolvedHazard2026.md) | 라벨 없는 단일세포 임베딩과 구간별 위험 모형을 연결 | 추적 시기에 따른 면역 세포 상태와 graft outcome의 연관을 검증 |
| [LongBench](youLongBenchLongReadRNA2026.md) | Matched bulk·single-cell·single-nucleus의 long-read 검출과 pseudobulk 일치도를 비교 | 냉동 생검 nuclei의 isoform 검출이 bulk와 얼마나 일치하는지 평가 |
| [Kidney rejection RNA–ATAC atlas](zhengKidneyAllograftSingleCellMultiomics2026.md) | 생쥐 이식편에서 시점별 면역세포 발현·접근성 지도 작성 | 사람 생검에서 SPP1⁺ 대식세포 상태와 섬유화 연관을 검증 |
| [BoundCell](wengBoundCellDonorPerturbation2026.md) | 짝지은 처리·대조 실험에서 반응 세포 비율 하한 추정 | 공여자 수와 공여자당 세포 수의 배분을 비교 |
| [PGD](rashidPlatformGeneDivergence2026.md) | 짝지은 bulk와 pseudobulk의 유전자별 플랫폼 효과를 추정 | 같은 환자의 생검에서 세포 유형별 회수 차이가 발현 서명에 주는 영향 점검 |
| [TenK10K effector genes](henryTenK10KEffectorGenes2026.md) | 28개 면역 세포 유형의 eQTL을 GWAS에 연결 | 혈액의 후보 조절 프로그램을 이식 조직에서 별도 검증 |
| [Digital-split-seq](zengDigitalSplitSeqMicrofluidics2026.md) | 병렬 액적 제어와 조합 인덱싱으로 단일핵 발현 측정 | 동결 생검에서 핵 회수율과 세포 조성 편향을 기존법과 비교 |

## 읽을 때 체크할 것

- Cell type annotation 성능과 patient-level phenotype prediction 성능을 분리해서 본다.
- Pretraining tissue, vocabulary, normalization, max sequence length가 내 kidney data와 맞는지 확인한다.
- Cell-level score를 patient-level score로 올릴 때 mean, median, p60/p75, MIL pooling을 비교한다.
- External scRNA-seq cohort에서는 common gene 재학습과 기존 checkpoint 재사용을 나누어 평가한다.
- Embedding이 biological state보다 protocol/platform을 먼저 분리하는지 domain classifier 또는 UMAP으로 점검한다.
