import json
from main import run
from signals.hiring_pain_detector import detect_hiring_pain
from utils.parser import clean_text

def detect_signals(event, context):

    # POST request
    if event.get("body"):
        body = json.loads(event["body"])

        company = body.get("company")
        url = body.get("url")
        text = clean_text(body.get("content", ""))

        signals = detect_hiring_pain(company, url, text)

    else:
        # GET request
        signals = run(return_data=True)

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(signals)
    }
