---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
---

# DNA-seq / Variant Analysis Paper Notes

DNA 분석 섹션은 WGS/WES/targeted sequencing에서 FASTQ를 variant interpretation으로 바꾸는 기본 흐름을 공부하기 위한 공간이다. 우선 short-read DNA-seq variant analysis를 중심으로 두고, 나중에 methylation, ATAC-seq, long-read, HLA typing은 별도 섹션으로 확장한다.

## 핵심 질문

- Read alignment, duplicate marking, base quality recalibration 같은 전처리가 variant call 품질에 어떤 영향을 주는가?
- SNP/indel, structural variant, copy-number alteration는 각각 어떤 evidence를 쓰는가?
- Germline variant와 somatic variant, single-sample calling과 joint calling은 어떻게 다른가?
- Variant annotation에서 transcript choice, population frequency, predicted consequence를 어떻게 해석해야 하는가?
- Transplant 연구에서는 donor/recipient genotype, HLA/KIR, eQTL, rejection-associated variant를 expression 분석과 어떻게 연결할 수 있는가?

## 공부 순서

| Paper | 초점 | 내 연구와 연결 |
| --- | --- | --- |
| [BWA](liBWAFast2009.md) | Burrows-Wheeler transform 기반 short-read alignment | WGS/WES read를 reference genome에 붙이는 출발점 |
| [SAMtools / SAM-BAM format](liSAMtools2009.md) | Alignment format과 BAM/VCF 처리 도구 | BAM/CRAM/VCF가 무엇을 담는지 이해하는 기본 문법 |
| [GATK Best Practices](vanDerAuweraGATKBestPractices2013.md) | FastQ-to-variant-call germline workflow | QC, duplicate marking, recalibration, variant filtering의 표준 흐름 |
| [FreeBayes](garrisonFreeBayes2012.md) | Haplotype-based small variant calling | GATK 외 Bayesian/haplotype variant caller 비교 후보 |
| [Manta](chenMantaRapid2016.md) | Structural variant와 medium-sized indel detection | Paired-end/split-read evidence로 deletion, duplication, inversion 등을 찾는 방법 |
| [Ensembl VEP](mclarenVEP2016.md) | Variant consequence annotation | VCF를 gene/transcript/protein-level consequence로 해석하는 기본 도구 |
| [Pangenome-assisted long-read somatic SV calling](qinImprovingLongReadSomatic2026.md) | Pangenome·personal assembly로 reference mismatch 유래 false positive 제거 | 이식 후 종양·클론성 질환 또는 donor–recipient 차이의 거짓 somatic call을 줄이는 참고 |
| [DNT diploid genomic foundation model](leibDNTDiploidGenomic2026.md) | Zygosity·allele dosage·cis/trans phase를 한 sequence로 표현하는 tokenizer | Donor·recipient phased genotype을 genomic FM에 넣을 때 haploid 표현의 손실을 점검 |
| [ContextSV](perdomoLongReadDetection2026.md) | Alignment·coverage·SNV allele frequency·genomic context를 결합한 long-read SV caller | 복잡 CNV/SV와 expression outlier를 연결하기 전 보완적 call 및 검증 전략 참고 |
| [dicast](alaviDicastMachineLearning2026.md) | Multi-caller short-read SV를 alignment·genomic-context feature로 ML scoring | Donor·recipient WGS에서 높은 precision으로 SV 후보를 넓힌 뒤 expression outlier와 연결하는 후보 |
| [Long-read SV caller benchmark](shiComprehensiveEvaluationStructural2026.md) | PacBio CLR/CCS·ONT 20개 dataset에서 germline/somatic caller 14개를 12차원 평가 | Donor/recipient 또는 post-transplant clonal 분석에서 platform·coverage별 caller를 고르는 기준 |
| [GIAB HG002 v5.0q benchmark](olsonGIABHG002Benchmark2026.md) | Assembly 기반 small/SV truth set 확장 | Donor·recipient WGS caller와 HLA/SV QC의 재현 가능한 기준 |
| [scTAPAS](kockelberghScTAPASDonorGenotypes2026.md) | scRNA-seq에서 donor genotype 복원 | 별도 array가 없는 PBMC·biopsy에서 HLA/eQTL 후보를 검토 |
| [GLARE](haasGLAREGenomicLanguage2026.md) | Genomic LM을 이용한 taxon·database shift-robust TE superfamily 분류 | RNA-seq TE signal을 해석하기 전 repeat annotation 품질을 점검하는 후보 |
| [Songbird](wesleyWaveletBasedWhole2026.md) | Tn5 fragment geometry와 wavelet을 이용한 WGD-aware scWGS copy-number calling | Post-transplant malignancy의 cell-level CNA·ploidy를 orthogonal assay와 검증하는 후보 |
| [DNA-LLM2Vec](liangDNALLM2VecArchitectureAware2026.md) | Causal DNA decoder를 bidirectional frozen encoder로 task별 적응 | Donor·recipient variant의 distal eQTL·regulatory effect embedding 후보 |
| [Short-read SV analysis standards](slimmerTowardsStandardsStructural2026.md) | 16개 caller와 ensemble의 exact breakpoint·size benchmark | SV–expression outlier 연결 전 caller·merging·orthogonal validation 기준 |
| [UK Biobank phenome-wide SV map](atanurPhenomeWideStructural2026.md) | 467,152 WGS에서 160만 SV와 임상·단백질 phenotype의 대규모 연관 지도 | 신기능·면역 관련 donor/recipient SV 후보를 biopsy expression과 교차하는 자원 |
| [DCSMAP](yangDCSMAPHybridPangenome2026.md) | 선형 reference와 pangenome을 결합해 diverse genome의 small-variant calling을 개선 | Donor·recipient ancestry에 따른 reference bias를 줄인 뒤 eQTL·ASE와 biopsy expression을 연결하는 후보 |
| [SomatiX](liuSomatiXAccurateEfficient2026.md) | Matched tumor-normal long-read의 allele-aware somatic SNV calling | Post-transplant malignancy·clonal hematopoiesis 변이를 expression clone과 연결할 때 platform·VAF별 검증 후보 |
| [JANUS](karaSomaticStructuralVariation2026.md) | Matched tumor-normal HiFi read의 personal pangenome graph에서 somatic SV를 joint calling | 여러 시점 post-transplant tumor의 low-purity SV를 expression outlier와 연결하는 후보 |
| [SwiftLD](christensenEuropeanLDProxies2026.md) | vcftools와 byte-identical한 accelerated pairwise LD 계산 | Donor·recipient ancestry별 fine-mapping·eQTL LD를 빠르게 만들되 proxy transfer loss를 점검 |
| [ModBERT](bolzanModBERTDNAModification2026.md) | Variant와 CpG methylation을 확률적 five-letter genome으로 함께 모델링 | Donor·recipient 개인 genome의 regulatory variant를 methylation·ASE·expression outlier와 연결하는 후보 |
| [bronko](doughtyBronkoAlignmentFree2026.md) | K-mer pseudo-pileup과 streaming noise model을 이용한 alignment-free viral variant 탐지 | 면역억제 환자의 바이러스 재활성화·intrahost evolution을 빠르게 screening하되 germline caller와 구분 |
| [SuSiE-OUT](weinstockExcludedCausalVariants2026.md) | Input에서 빠진 causal variant가 proxy PIP를 부풀리는 문제를 모델링 | Rejection GWAS·eQTL fine-mapping 전 rare variant·indel filter의 gene-prior 왜곡을 sensitivity analysis |
| [Long-read SV local-assembly benchmark](mirusEvaluatingLocalAssembly2026.md) | HiFi·ONT의 다섯 consensus 전략을 read quality·flank·전처리별로 분해 비교 | Donor·recipient SV와 expression outlier를 연결하기 전 platform별 local assembly 안정성을 점검 |
| [AlphaGenome 2](gayosoAlphaGenome2Predicts2026.md) | Cell-state condition을 사용한 non-coding variant effect와 enhancer–gene 예측 | Donor·recipient regulatory variant를 biopsy cell-state eQTL·ASE·chromatin evidence로 우선순위화 |
| [HapAdapter](rozowskyHapAdapterTransferLearning2026.md) | Haploid DNA FM을 phased diploid personal genome의 allele-specific assay에 적응 | Donor·recipient haplotype의 regulatory effect를 ASE·eQTL·biopsy expression과 교차 검증 |
| [Difficult-region small-variant benchmark](zhangStratifiedBenchmarkPerformance2026.md) | HG002에서 short/HiFi caller를 mappability·segmental duplication·depth별 비교 | HLA·duplicated immune locus처럼 short-read depth로 해결되지 않는 영역의 long-read 우선순위를 정함 |
| [TRumut](kimPangenomeConservedKmers2026.md) | Conserved k-mer anchor로 alignment 없이 long-read tandem-repeat mutation을 호출 | Donor·recipient repeat variation 또는 clonal event를 expression outlier와 연결하기 전 보완적 caller로 평가 |
| [Pharmacogene calling benchmark](kennedyPharmacogenomicToolBenchmark2026.md) | 환자 WGS의 CYP 등 6개 pharmacogene 호출을 orthogonal genotyping과 비교 | CYP3A5 genotype을 약물 노출·graft outcome과 연결하기 전 일치도 평가에 참고 |
| [scVarSim](wangScVarSimNucleotideSimulation2026.md) | RNA read에서 변이·editing 검출기가 서로를 오탐하는 조건을 모의 평가 | 이식 조직의 RNA 기반 genotype을 paired DNA로 교차 확인 |
| [Phased MHC and HLA catalog](andradePhasedMHCVariantCatalog2026.md) | 다양한 집단의 WGS로 HLA allele과 3.45 Mb MHC 위상화 변이를 연결 | Donor·recipient의 HLA와 주변 haplotype을 독립 typing과 대조 |
| [RNAProfile-Q](dingRNAProfileQ2026.md) | Assay 조건으로 RNA 조절을 예측하고 6개 유전자에서 splice-disrupting variant 순위를 평가 | Candidate splice variant를 biopsy junction coverage나 long-read 자료와 대조 |
| [SVTP](huSVTPPangenomeGenotyping2026.md) | 팬게놈 haplotype과 long read로 알려진 SV의 유전형을 결정 | 공여자·수혜자 자료에서 복잡 좌위의 깊이별 유전형 완결성 확인 |

## 분석 체크리스트

- Reference genome build, annotation version, contig naming이 모든 단계에서 일치하는지 확인한다.
- Mapping quality, coverage, duplication rate, insert size, contamination, sex check 같은 sample-level QC를 먼저 본다.
- Germline 분석에서는 joint calling과 population frequency filtering을, somatic 분석에서는 matched normal과 tumor purity를 구분한다.
- Variant annotation은 transcript choice에 따라 consequence가 바뀔 수 있으므로 canonical transcript와 MANE/Ensembl/RefSeq 기준을 기록한다.
- RNA-seq와 결합할 때는 expression outlier, allele-specific expression, eQTL, donor/recipient genotype mismatch를 별도 가설로 둔다.
