# Marketing Analytics Lite

Reads a campaign CSV and outputs a clean markdown performance report.

## Run
pip install -r requirements.txt
python -m src.analyze --csv data/sample_campaigns.csv --out REPORT.md

## Tests
python -m pytest