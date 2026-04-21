from utils.fetcher import load_local_data
from utils.parser import clean_text
from signals.hiring_pain_detector import detect_hiring_pain
import json

INPUT_FILE = "data/sample_data.json"
OUTPUT_FILE = "output/signals.json"

def run(return_data=False):
    data = load_local_data(INPUT_FILE)
    all_signals = []

    for item in data:
        company = item["company"]
        url = item["url"]
        text = clean_text(item["content"])

        signals = detect_hiring_pain(company, url, text)
        all_signals.extend(signals)

    # save
    with open(OUTPUT_FILE, "w") as f:
        json.dump(all_signals, f, indent=2)

    print("Signals saved to output/signals.json")

    if return_data:
        return all_signals
