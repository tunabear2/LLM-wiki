---
type: paper
status: reference
rag_priority: medium
updated: '2026-12-27'
tags:
- wiki/paper
---

# Microarray Analysis Paper Notes

Microarray 분석 섹션은 probe-level intensity에서 normalized expression matrix, differential expression, batch correction, public cohort reuse까지 이어지는 흐름을 공부하기 위한 공간이다. Kidney transplant 자료에서는 오래된 public cohort가 microarray인 경우가 많으므로, bulk RNA-seq/scRNA-seq와 함께 쓰려면 platform-specific bias를 먼저 이해해야 한다.

## 핵심 질문

- Probe-level signal을 gene-level expression으로 요약할 때 어떤 background correction, normalization, summarization이 들어가는가?
- Affymetrix, Illumina, Agilent 같은 array platform과 probe annotation 차이가 downstream DEG와 classifier에 어떤 영향을 주는가?
- Batch, lab, date, platform 차이를 biological signal과 분리할 수 있는가?
- Public GEO microarray cohort를 재사용할 때 raw CEL/IDAT 파일과 processed matrix 중 무엇을 써야 하는가?
- Microarray expression을 bulk RNA-seq 또는 scRNA-seq pseudobulk와 결합할 때 scale/dynamic range 차이를 어떻게 점검할 것인가?

## 공부 순서

| Paper | 초점 | 내 연구와 연결 |
| --- | --- | --- |
| [MIAME](brazmaMIAME2001.md) | Microarray experiment reporting standard | GEO/ArrayExpress metadata와 reproducibility를 점검하는 기준 |
| [GEO](barrettGEO2002.md) | Public gene expression repository | 신장이식 public cohort를 찾고 metadata를 재구성하는 출발점 |
| [RMA](irizarryRMA2003.md) | Affymetrix probe-level background correction, quantile normalization, summarization | CEL 파일에서 comparable expression matrix를 만드는 기본 preprocessing |
| [limma](smythLimma2004.md) | Linear model과 empirical Bayes moderated statistics | Microarray DEG와 covariate-adjusted analysis의 표준 baseline |
| [ComBat](johnsonComBat2007.md) | Empirical Bayes batch-effect correction | 여러 GEO cohort 또는 platform batch를 합칠 때 기본 보정법 |
| [SAM](tusherSAM2001.md) | Permutation/FDR 기반 microarray DEG scoring | 초기 high-dimensional DEG 분석과 FDR 사고방식 이해 |
| [RNA-Seq vs Microarray in Activated T Cells](zhaoComparisonRNASeqMicroarray2014.1.16..md) | Microarray와 RNA-seq platform 차이 | Microarray-to-RNA-seq/scRNA-seq transfer에서 dynamic range와 low-expression 차이 해석 |
| [Preprocessing stability beyond AUROC](zhengHighAUROCMask2026.md) | Cohort·platform shift에서 fixed-threshold failure와 sample-wise rank normalization 평가 | Rejection classifier의 AUROC와 실제 single-biopsy 의사결정 안정성을 분리해 검증 |
| [Pancreas-biopsy molecular rejection signatures](girmanovaMolecularRejectionSignatures2026.md) | Kidney-derived MMDx를 pancreas allograft biopsy에 전이하고 outcome과 비교 | 장기 간 molecular rejection signature 전이성과 외부검증 필요성을 직접 보여주는 사례 |
| [UCResponNet-X](topkaraogluUCResponNetXCrossPlatform2026.md) | 세 microarray cohort 학습 뒤 독립 RNA-seq cohort로 infliximab response 검증 | Legacy transplant array와 RNA-seq 사이 normalization 선택을 실증적으로 점검 |
| [ComboBatch](nikitinBenchmarkingBulkTranscriptomic2026.md) | 4개 platform·88개 lymphoma cohort에서 harmonization 조합 2,234개를 비교 | Legacy transplant microarray와 RNA-seq를 합칠 때 subtle rejection signal 보존 여부를 다중 metric으로 평가 |
| [EXPRESSO](palMachineLearningFramework2026.md) | RNA-seq·microarray cohort를 rank-normalize해 치료별 response model을 학습·외부 검증 | Legacy array와 RNA-seq를 함께 쓰는 rejection response model에서 platform transfer를 점검하는 사례 |
| [Microarray deconvolution benchmark](kamaliBenchmarkingCellType2026.md) | FACS truth와 scRNA reference에서 10개 방법·probe 처리·normalization을 비교 | Legacy allograft array의 면역·실질세포 조성을 추정할 때 tissue-specific 재검증이 필요한 기준 |
| [Hidden dependencies in microarray classifiers](krikunHiddenDependenciesEndometriosis2026.md) | CEL hash, outcome-informed ComBat와 scan-date confounding으로 외부검증 누수를 재구성 | GEO allograft cohort의 중복 biopsy·label leakage를 raw-file provenance와 fold-wise 보정으로 차단 |
| [Microarray–RNA-seq batch correction benchmark](sunEvaluatingMicroarrayRNASeqBatch2026.md) | Paired 표본에서 13개 보정법의 DE·군집화·예측을 비교하고 지도 보정의 outcome 누수를 평가 | Legacy allograft array와 RNA-seq의 DE·예측을 환자 단위로 분리해 검증 |
| [TabPFN cross-platform transfer](farooqTabPFNCrossPlatformLUAD2026.md) | GEO microarray의 학습 임계값을 외부 TCGA RNA-seq로 이전해 AUROC와 MCC를 비교 | 기존 allograft array 모델의 교차 플랫폼 판별력과 임계값 이전을 별도 검증 |
| [FoundationDX](iranpourFoundationDXCancerOutcomes2026.md) | 동일 bulk RNA 예후 모델을 외부 METABRIC microarray와 SCAN-B RNA-seq에 적용 | 기존 생검 array를 외부 검증에 활용하고 플랫폼별 보정 확인 |

## 단일세포 참조와 scFM

[Kamali 등](kamaliBenchmarkingCellType2026.md)은 혈액 세포의 microarray를 단일세포 발현 자료와 대조해 기존 분해법 10종을 평가했다. [DECONVersation](okuDECONVersationSingleCell2026.md)과 [UniCell Deconvolve](charytonowiczUniCellDeconvolve2023.md)는 bulk RNA-seq에 적용한 사례다. 이 접근을 microarray로 확장할 때는 probe를 유전자에 대응시킨 뒤 모델이 인식하는 유전자의 비율과 세포군별 추정 오차를 함께 기록한다.

## 분석 체크리스트

- Raw data가 있으면 platform별 표준 preprocessing(RMA/neqc 등)을 우선 검토한다.
- Probe ID를 gene symbol로 바꿀 때 multiple probes per gene, outdated annotation, cross-hybridization을 기록한다.
- PCA/MDS에서 batch, platform, disease label, center, sample date가 어떻게 분리되는지 먼저 본다.
- DEG 분석에는 fold change, moderated statistic, adjusted P-value, effect direction을 함께 확인한다.
- RNA-seq와 결합할 때는 gene intersection, per-platform normalization, external validation을 분리해서 설계한다.
