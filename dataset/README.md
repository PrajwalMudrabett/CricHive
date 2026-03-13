# IPL Dataset Setup

## Required Files

This project requires two CSV files:
- `matches.csv` - Contains match-level information
- `deliveries.csv` - Contains ball-by-ball delivery data

## How to Get the Data

### Option 1: Kaggle (Recommended)
1. Visit: https://www.kaggle.com/datasets/ramjidoolla/ipl-data-set
2. Download the dataset
3. Extract `matches.csv` and `deliveries.csv` to this folder

### Option 2: Alternative Source
Visit: https://www.kaggle.com/datasets/patrickb1912/ipl-complete-dataset-20082020

## File Structure

After downloading, your dataset folder should contain:
```
dataset/
├── matches.csv
├── deliveries.csv
├── .gitkeep
└── README.md
```

## Verify Data

Once you have the CSV files, run:
```bash
cd analytics
python player_stats.py
```

This will process the data and populate MongoDB.
