# HR Employee Attrition Analysis

Cleaning, exploring and visualising the IBM HR Analytics dataset to find what is linked to employees leaving.

## Project structure
```
Task_4_Report and Presentation/
├── clean_data.csv
├── notebooks/visualisations.ipynb
├── reports/
│   ├── summary.md
│   ├── report.html
│   └── figures/
├── requirements.txt
└── README.md
```

## How to run
1. Install Python 3.10 or newer.
2. Install the packages: `pip install -r requirements.txt`
3. Open the notebook: `jupyter notebook notebooks/visualisations.ipynb`
4. Run **Kernel -> Restart Kernel and Run All Cells**. The five charts are saved to `reports/figures/`.
5. Export the report: `jupyter nbconvert --to html notebooks/visualisations.ipynb`

## Findings
See `reports/summary.md`.

## Data note
Missing values and duplicates were added deliberately to the original dataset to practise cleaning.