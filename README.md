# AI Frameworks — Weekly Problem Sets

This repository contains my solutions, exercises, and supporting materials for the weekly problem sets in the **AI Frameworks** module. I used different tools and frameworks for different problems to demonstrate how I can choose and apply an appropriate approach, from logic programming and data preparation to classical machine learning, neural networks, and image processing.

## Name: Rash Paul Wadhwa
Student ID: 25208400

## Repository map

The work is grouped by the week or weeks covered. Each folder contains the relevant Jupyter notebooks, code, and, where needed, data or generated results.

| Folder | Topics and examples |
| --- | --- |
| `Week1/` | Logic programming with `kanren`; family relationships and array exercises |
| `Week2/` | Data preprocessing for Airbnb and house prices, plus PyTorch classification exercises |
| `Week3&4/` | Car evaluation classification and Iris clustering |
| `Week5/` | Linear and logistic regression exercises using diabetes, breast-cancer, and text-derived data |
| `Week7/` | Exploratory data analysis, feature engineering, and feature selection for house prices |
| `Week8/` | PyTorch fundamentals, neural-network classification and regression, and FashionMNIST data |
| `Week9/` | OpenCV image processing and PyTorch CNN image classification |

Some notebooks use local datasets and save processed data, charts, or model evaluation results alongside the exercises. Dataset notes are available in [Week2 house prices](Week2/data/house_prices/README.md) and [Week8 banknote data](Week8/data/README.md).

## Learning path

```mermaid
flowchart TD
    A["AI Frameworks weekly problem sets"]
    A --> W1["Week 1 · Logic programming"]
    A --> W2["Week 2 · Data preparation and PyTorch"]
    A --> W34["Weeks 3–4 · Classification and clustering"]
    A --> W5["Week 5 · Regression and classification"]
    A --> W7["Week 7 · EDA and feature engineering"]
    A --> W8["Week 8 · Neural networks"]
    A --> W9["Week 9 · Image processing and CNNs"]
```

## Tools and frameworks

The problems use a range of tools according to the task:

- **Jupyter notebooks** for interactive coding, experimentation, and explanations.
- **kanren** for relational and logic-programming exercises.
- **NumPy, pandas, and scikit-learn** for data handling, preprocessing, regression, clustering, and classical classification.
- **PyTorch and torchvision** for neural-network, image-classification, and CNN exercises.
- **OpenCV (`opencv-python`)** for image transformations, thresholding, and edge detection.
- **Matplotlib, seaborn, and Plotly** for visualising data and results.

## Setup on Windows (PowerShell)

Run these commands from the repository root in **PowerShell**:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks the virtual environment activation script, allow it for the current PowerShell process and activate again:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\.venv\Scripts\Activate.ps1
```

In VS Code, install or enable the Python and Jupyter extensions, open a notebook, and select the repository's `.venv` Python interpreter as its kernel. The project dependencies are listed in [`requirements.txt`](requirements.txt).

### Optional Kaggle API access

The Week 2 house-prices notebook uses the included CSV generated from OpenML, so reviewers do **not** need a Kaggle token to run the checked-in exercise. If you independently choose to download data directly from Kaggle, use your own Kaggle API token and keep its `kaggle.json` file in your Windows user configuration folder, `$env:USERPROFILE\.kaggle\kaggle.json`. The Kaggle CLI reads the locally stored token when run from the terminal; do not pass the token value as a command-line argument. Create the folder in PowerShell with:

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.kaggle"
```

Place the downloaded token file there locally; do not paste the token value into a command, commit `kaggle.json`, or share it in screenshots or logs. Reviewer note: explain why a direct Kaggle download is needed before requesting credentials; it is unnecessary for the included Week 2 dataset and notebook.

If the Kaggle CLI reports that the `six` package is missing, run the optional command documented in [`commands.txt`](commands.txt) from PowerShell:

```powershell
uv tool install --with six --force kaggle
```

This reinstalls the Kaggle CLI with `six` available in its tool environment; you only need it if that missing-package error occurs.

## Running the work

Open the relevant weekly folder and run its `.ipynb` notebook in order, following the markdown instructions in each notebook. Some exercises expect their supplied data files to remain in the repository's folder structure. Results folders contain generated artifacts from selected exercises; rerun the corresponding notebook to reproduce them.

## Data and attribution

Use the dataset documentation and source references included in the repository. For example, the house-prices data provenance is described in [Week2/data/house_prices/README.md](Week2/data/house_prices/README.md), and the banknote dataset source and license are documented in [Week8/data/README.md](Week8/data/README.md). Refer to those sources for dataset-specific attribution and usage terms.
