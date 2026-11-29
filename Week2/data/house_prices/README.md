# Kaggle House Prices data copy

This local `train.csv` was generated from OpenML dataset 42165 (`house_prices`, version 1), whose metadata identifies the Kaggle House Prices competition as the original source. It contains 1,460 labeled houses and 81 columns, including `Id` and `SalePrice`.

- Original competition and field descriptions: https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data
- Public data copy: https://www.openml.org/d/42165
- OpenML metadata is recorded in `source.json`.
- Acquisition: `sklearn.datasets.fetch_openml(data_id=42165, as_frame=True, cache=False)`, then `frame.to_csv(..., index=False)`.

The CSV is a serialization of the OpenML frame, rather than a byte-for-byte download of Kaggle's original CSV. No competition submission data or labels are invented. The notebook creates an 80/20 labeled holdout from this training file; Kaggle's separate, unlabeled `test.csv` is not used.

This dataset supports the Week 2 house-prices preprocessing exercise in [`kaggle_house_prices_preprocessing.ipynb`](../../kaggle_house_prices_preprocessing.ipynb). See the [repository overview](../../../README.md) for the AI Frameworks weekly problem sets, setup instructions, and tools used.
