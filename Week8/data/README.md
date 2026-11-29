# Banknote Authentication data

`data_banknote_authentication.txt` is the unmodified data file from UCI.

- Creator: Volker Lohweg (2012).
- Source: https://archive.ics.uci.edu/dataset/267/banknote+authentication
- DOI: https://doi.org/10.24432/C55P57
- Download: https://archive.ics.uci.edu/static/public/267/banknote+authentication.zip
- License: Creative Commons Attribution 4.0 International (CC BY 4.0).
- Columns (no header): variance, skewness, kurtosis, entropy, class.
- Original size: 1,372 rows, four features, binary integer target.

The notebook uses the conventional class interpretation 0 = genuine and 1 = forged. UCI's variable table does not explicitly define the numeric target codes. The notebook removes 24 exact duplicate rows before splitting the data; this cached source file is unchanged.

This dataset supports the Week 8 banknote classification exercise in [`classification_nn_banknote.ipynb`](../classification_nn_banknote.ipynb). See the [repository overview](../../README.md) for the AI Frameworks weekly problem sets, setup instructions, and tools used.
