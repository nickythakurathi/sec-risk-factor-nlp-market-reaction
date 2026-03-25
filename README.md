# SEC Risk Factor NLP and Market Reaction

## Project Overview

This repository presents an exploratory empirical research project examining whether the language used in SEC risk factor disclosures is associated with short-horizon stock market reactions. The project extracts narrative risk disclosures from firm filings, transforms those disclosures into interpretable financial NLP features, merges the resulting measures with market data, and estimates regression models linking disclosure tone and uncertainty to forward returns. The broader goal is to study whether narrative disclosure content contains measurable information that may be reflected in asset prices.

## Research Motivation

Corporate disclosures contain substantial information in narrative form, particularly in sections devoted to the discussion of business risk. Risk factor disclosures are designed to communicate uncertainty, exposure, and potential sources of adverse outcomes, yet much of that information is embedded in text rather than in structured numeric fields. This makes them a natural setting for textual analysis. By applying NLP methods to financial disclosures, this project converts qualitative language into measurable variables that can be studied empirically.

The motivation for this analysis is grounded in the idea that the way firms describe risk may contain information that is relevant for investors. If disclosures differ meaningfully in tone, legal emphasis, or uncertainty language, those differences may be related to how markets react after the filing becomes public. The project therefore combines textual analysis with an empirical finance framework in order to study whether disclosure language has observable market associations.

## Research Question

The central question of the project is whether linguistic characteristics extracted from SEC risk factor disclosures help explain short-horizon post-filing stock returns. More specifically, the analysis evaluates whether tone, uncertainty-related language, litigious language, and disclosure length are associated with one-day and five-day forward returns following the filing date.

## Data

The project uses extracted SEC risk factor text together with firm-level market data aligned to filing dates. The textual component consists of risk factor disclosures collected from SEC filings and stored at the document level. These filings are linked to firm identifiers and dates, allowing them to be merged with market variables such as returns, price, and volatility. The repository includes raw extracted text, processed textual features, the merged analysis dataset, and regression output tables.

The data pipeline also records extraction failures. This is important because section-level text extraction from SEC filings is not always perfectly reliable across filing formats. By explicitly retaining failed extractions, the project maintains transparency regarding data quality and sample construction.

## Methodology

The project follows a structured text-to-analysis workflow. First, SEC filing text is collected and the risk factor section is identified. Second, the extracted text is converted into a set of structured linguistic measures. Third, those measures are merged with prepared market data using firm and date identifiers. Finally, the merged dataset is used to estimate regression models relating disclosure language to short-horizon returns.

This workflow is designed to move from unstructured narrative disclosure to interpretable empirical evidence. Rather than treating the text as an isolated artifact, the project places the text within a broader analytical framework that connects disclosure content to market outcomes.

## NLP and Textual Analysis Approach

The textual analysis is based on interpretable, domain-relevant linguistic features constructed from SEC risk factor disclosures. This approach is particularly appropriate in financial settings because the objective is not only to detect language patterns, but also to assign clear conceptual meaning to those patterns. Risk disclosures are rich in cautionary, legal, and uncertainty-related language, and those dimensions can be measured directly through feature engineering.

The project uses document-level indicators such as total word count, unique word count, and log-transformed disclosure length. It also uses lexical category counts and normalized ratios capturing positive tone, negative tone, uncertainty, litigiousness, constraining language, superfluous language, and modal strength. A net sentiment measure summarizes the overall balance between positive and negative tone. By normalizing these counts relative to document length, the analysis makes disclosures more comparable across firms and filings of different sizes.

## Feature Construction

The engineered feature set is intended to capture multiple dimensions of disclosure language. Length-based variables provide a measure of the overall scale and complexity of each filing. Sentiment-related features capture directional tone, while uncertainty and litigiousness are meant to reflect specific forms of cautionary and legal-risk communication that are especially relevant in SEC disclosures. Modal-strength indicators further characterize how strongly or weakly firms frame statements about risk.

For the regression analysis, the main explanatory variables are net sentiment, uncertainty ratio, litigious ratio, and log total words. These variables were selected because they represent conceptually meaningful aspects of disclosure language while keeping the empirical specification interpretable and parsimonious.

## Empirical Strategy

The empirical analysis estimates ordinary least squares regressions in which short-horizon forward returns are the dependent variables. Two models are considered: one using one-day forward return and another using five-day forward return. In both models, the explanatory variables are net sentiment, uncertainty ratio, litigious ratio, and log disclosure length.

This specification is intended as a baseline empirical test rather than a fully saturated financial model. The goal is to examine whether interpretable textual indicators exhibit directional relationships with post-filing returns, while controlling for document scale. The resulting models provide an initial view of whether narrative risk disclosures contain measurable variation that is associated with market outcomes.

## Results

The analysis produces exploratory rather than definitive results. The estimated models show that textual characteristics of risk disclosures can be linked to forward returns in directionally meaningful ways, but the statistical evidence remains limited. Net sentiment appears positively related to both one-day and five-day forward returns, while litigious language appears negatively related to returns. Uncertainty-related language also shows a positive estimated association in the current sample. However, these relationships are not statistically strong at conventional significance levels.

The modest explanatory power of the models and the lack of statistically significant coefficients suggest that the findings should be interpreted with caution. The results are best viewed as evidence that the pipeline is analytically coherent and capable of generating economically interpretable signals, while also showing that a larger sample and richer specification would be necessary for stronger inference.

## Interpretation of Findings

The project’s findings are consistent with the idea that narrative disclosure language may contain useful economic information, but they do not support strong predictive claims in their current form. One important contribution of the analysis is that it demonstrates a complete research workflow: unstructured filing text is systematically transformed into interpretable NLP features and then connected to market outcomes through a transparent empirical model.

Even where statistical inference is weak, the descriptive properties of the extracted text remain informative. Risk factor disclosures are generally long, negative in tone, and rich in uncertainty-related language, which is consistent with the institutional role of these filings. This supports the validity of the extraction and feature-construction process and shows that the project captures plausible aspects of financial risk communication.

## Limitations

The primary limitation of the current study is sample size. Although the text extraction stage produces a useful set of disclosures, the final regression sample is smaller once complete market data requirements are imposed. This reduces statistical power and limits the strength of inference. A second limitation is that the empirical specification is intentionally simple and does not yet include a broader set of firm-level or industry-level controls. A third limitation is that the textual analysis is dictionary-based and therefore prioritizes interpretability over deeper contextual semantic representation.

These limitations do not undermine the value of the project, but they do define its scope. The repository should therefore be understood as a structured exploratory study and proof of concept rather than a final or exhaustive model of disclosure effects.

## Future Improvements

There are several natural directions for extending this work. The first is to increase the sample across more firms, filing dates, and reporting periods. A second is to incorporate richer financial controls and benchmark-adjusted return measures in order to improve the empirical design. A third is to compare the current interpretable lexical features with embedding-based or transformer-based textual representations. Additional work could also examine whether disclosure language is more strongly related to volatility, risk repricing, or cross-sectional heterogeneity across industries than to simple forward returns alone.

## Repository Structure

The repository is organized to separate raw data, processed datasets, model outputs, notebooks, and source code. Raw extracted filing text and market data are stored under the data directory, while processed feature tables and regression results are stored in dedicated processed and results folders. The src directory contains modular Python scripts corresponding to the main stages of the analytical workflow. This structure is intended to make the project easier to navigate, reproduce, and extend.

## Reproducibility

To reproduce the current outputs, install the required Python packages listed in `requirements.txt`, place the datasets in the directory structure used by the repository, and run the analysis scripts in sequence. The most important executable script in the current version is the regression module, which reads the merged analysis dataset and regenerates the coefficient and model summary tables.

A virtual environment is recommended for dependency management. Once the environment is activated and the requirements are installed, the regression results can be regenerated directly from the processed analysis dataset using the script in `src/run_regressions.py`.
