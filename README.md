# Signal Detection System

## Objective

This project detects hiring-related operational pain signals from public or sample data sources. These signals can be used for contextual outreach by platforms like Vikaas.ai.

---

## Features

* Modular and serverless-style architecture
* Rule-based signal detection
* Hiring pain classification (e.g., recruiter overload, interview delay)
* JSON output generation

---

## Project Structure

```
signal_detection_project/
│
├── main.py
├── config.py
├── data/
├── signals/
├── utils/
└── output/
```

---

## Setup Instructions

1. Create virtual environment:

```
python -m venv venv
```

2. Activate environment:

```
venv\Scripts\activate
```

3. Install dependencies:

```
pip install requests beautifulsoup4
```

---

## How to Run

```
python main.py
```

Output will be saved in:

```
output/signals.json
```

---

## Input Data

Sample input is stored in:

```
data/sample_data.json
```

---

## Output Format

Each detected signal includes:

* company
* signal_type
* pain_type
* matched_keywords
* signal_score
* detected_at
* reason

---

## Technologies Used

* Python 3
* JSON
* Modular architecture


## Design Explanation

### Data Ingestion

The system uses sample JSON data as the input source. The data is loaded using a dedicated fetcher module, ensuring separation of concerns. This approach allows easy extension to RSS feeds or public web pages in the future.

---

### Parsing Logic

Text data is cleaned using a parser module that normalizes text by converting it to lowercase and removing unnecessary whitespace. This ensures consistent keyword matching.

---

### Signal Detection

A rule-based approach is used to detect hiring pain signals. Predefined keyword sets are mapped to different pain categories such as recruiter overload, interview delays, inconsistent evaluation, and hiring quality issues.

---

### Scoring Logic

Signal strength is calculated based on the number of matched keywords. A base score is assigned, and additional weight is added per keyword match, capped at 100.

---

### Output Generation

Detected signals are stored in a structured JSON format. This makes the output machine-readable and easy to integrate with downstream systems.

---

### Assumptions

* Input text contains relevant hiring-related content
* Keyword-based detection is sufficient for initial signal extraction
* No external APIs are required

---

### Limitations

* Rule-based system may miss context or nuanced meanings
* Limited to predefined keywords
* No real-time data ingestion implemented
