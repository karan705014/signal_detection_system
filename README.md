# Signal Detection System

## Objective

This project detects hiring-related operational pain signals from public or sample data sources. These signals can be used for contextual outreach by platforms like Vikaas.ai.

---

## Features

* Modular architecture (signals, utils, main)
* Rule-based signal detection
* Hiring pain classification (recruiter overload, interview delay, etc.)
* Structured JSON output
* Serverless-compatible execution

---

## Project Structure

```
signal_detection_project/
│
├── main.py
├── handler.py
├── serverless.yml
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

4. Install Serverless Framework:

```
npm install -g serverless
```

---

## How to Run

### Option 1: Run as Python Script

```
python main.py
```

---

### Option 2: Run using Serverless Framework (Required)

```
serverless invoke local -f detectSignals
```

This simulates AWS Lambda execution locally.

---

### Optional: Run as API (Serverless Offline)

```
serverless offline
```

Access API:

```
http://localhost:3000/detect
```

---

## Input Data

Sample input is stored in:

```
data/sample_data.json
```

---

## Output

Generated signals are saved in:

```
output/signals.json
```

---

## Output Format

Each detected signal includes:

* company
* signal_type
* pain_type
* source_url
* matched_keywords
* signal_score
* detected_at
* reason

---

## Technologies Used

* Python 3
* JSON
* Serverless Framework
* Modular backend architecture

---

## Design Explanation

### Data Ingestion

The system uses sample JSON data as the input source. The data is loaded using a dedicated fetcher module, ensuring separation of concerns. This approach allows easy extension to RSS feeds or public web pages.

---

### Parsing Logic

Text data is cleaned using a parser module that normalizes text by converting it to lowercase and removing unnecessary whitespace.

---

### Signal Detection

A rule-based approach is used to detect hiring pain signals. Predefined keyword sets are mapped to different pain categories such as:

* recruiter overload
* interview delays
* inconsistent evaluation
* hiring quality issues

---

### Scoring Logic

Signal strength is calculated based on the number of matched keywords. A base score is assigned, and additional weight is added per keyword match, capped at 100.

---

### Output Generation

Detected signals are stored in structured JSON format, making them machine-readable and easy to integrate with downstream systems.

---

### Assumptions

* Input text contains relevant hiring-related content
* Keyword-based detection is sufficient for MVP
* No external APIs are required

---

### Limitations

* Rule-based system may miss context or nuanced meaning
* Dependent on predefined keywords
* No real-time ingestion implemented

---

### Future Improvements

* Integration with RSS feeds and real-time data sources
* NLP-based semantic signal detection
* Deployment using AWS Lambda + event triggers

---

## Conclusion

The system is designed using a modular and serverless-compatible architecture. It can be executed locally using the Serverless Framework and extended for real-time scalable processing.
