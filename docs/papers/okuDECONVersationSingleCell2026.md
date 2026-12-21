---
type: paper
status: reference
rag_priority: high
updated: '2026-12-21'
tags:
- wiki/paper
---

# DECONVersation: Single Cell Foundation Model-Derived Embeddings for Robust Cell Type Deconvolution of Bulk RNA-seq

## 기본 정보

- Citation key: `okuDECONVersationSingleCell2026`
- Item type: preprint
- Authors: A. Oku; H. Geiger; N. Robine; R. Fu
- DOI: 10.64898/2026.10.02.756356
- URL: [bioRxiv](https://doi.org/10.64898/2026.10.02.756356) · [코드 및 평가 데이터 설명](https://github.com/nygenome/DECONVersation) · [Zenodo 데이터와 실행 환경](https://zenodo.org/records/22949405)
- Source/date: bioRxiv v2, revised 2026-11-10 (v1 posted 2026-10-09)

## 1. 한 줄 요약

DECONVersation은 pretrained 또는 fine-tuned scFM embedding과 non-negative least squares를 결합해 marker 선택 없이 bulk RNA-seq cell-type proportion을 추정한다.

## 2. 왜 중요한가

Single-cell FM의 representation을 bulk deconvolution이라는 새로운 downstream task로 확장하고 MuSiC, DWLS, BayesPrism과 비교한다. Tissue-specific fine-tuning이 성능을 높였다는 결과는 범용 embedding만으로 충분하지 않을 수 있음을 보여준다.

### 모델과 검증 데이터

세포 유형별 평균 발현과 bulk 시료의 발현을 같은 모델로 각각 임베딩한다. 각 세포 유형의 임베딩을 얼마나 섞어야 bulk 임베딩에 가까워지는지 비음수 최소제곱법(NNLS)으로 구한다. 여기서 추정하는 값은 **세포 유형별 비율**이다. 시료별로 각 세포 유형의 유전자 발현을 복원하는 단계는 포함하지 않는다.

- Geneformer, Cell2Sentence, scGPT, CellHermes를 평가했다. 실제 bulk 6개는 말초혈액 단핵세포(PBMC) 3개, 세포주 혼합물, 전전두피질, 망막이다. 자궁내막과 폐종양은 pseudobulk 평가에 사용했다.
- [원문 결과](https://www.biorxiv.org/content/10.64898/2026.10.02.756356v1.full)에서 미세조정한 Cell2Sentence-2B와 Geneformer가 기존 방법 중 성능이 높았던 DWLS와 경쟁했다. Geneformer는 추가 학습 없이도 유용했고 scGPT의 성능은 데이터셋에 따라 달랐다. 모든 조직에서 우세한 방법은 없었다.
- 임베딩이 발현량의 선형 혼합 관계를 보존하는 정도는 실측 비율로 확인해야 한다. 특히 microarray를 입력으로 한 검증은 이 연구에서 확인되지 않았다.

### 함께 볼 자료

- [UniCell Deconvolve](charytonowiczUniCellDeconvolve2023.md) — 가상 혼합물로 세포 비율 예측을 미리 학습한 모델
- [Ye의 공개 벤치마크](yeMultiFoundationModelBenchmark2026.md) — 임베딩을 고정한 경우와 미세조정한 경우의 비교
- [Kamali 등의 microarray 연구](kamaliBenchmarkingCellType2026.md) — 마이크로어레이에서 검증한 기존 기법과 전처리 조건

## 3. 내 연구에 연결할 점

Kidney transplant bulk biopsy에서 immune, endothelial, tubular composition을 추정할 직접 후보지만, donor-level split과 rejection-associated state 누락, reference imbalance, absolute-fraction calibration을 별도로 검증해야 한다.

## 4. Bibliography

Oku, A., H. Geiger, N. Robine, and R. Fu. "DECONVersation: Single Cell Foundation Model-Derived Embeddings for Robust Cell Type Deconvolution of Bulk RNA-seq." _bioRxiv_, 2026. [https://doi.org/10.64898/2026.10.02.756356](https://doi.org/10.64898/2026.10.02.756356).
