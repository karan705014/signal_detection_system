from datetime import datetime
from utils.scorer import calculate_score

PAIN_KEYWORDS = {
    "recruiter_overload": [
        "overwhelmed",
        "too many resumes",
        "high volume hiring"
    ],
    "interview_delay": [
        "slow hiring",
        "takes weeks",
        "delayed interviews"
    ],
    "inconsistent_evaluation": [
        "inconsistent interview",
        "biased interviews",
        "no standard process"
    ],
    "hiring_quality": [
        "poor hiring",
        "bad hires",
        "low quality hiring"
    ]
}

def detect_hiring_pain(company, url, text):
    results = []

    for pain_type, keywords in PAIN_KEYWORDS.items():
        matched_keywords = []

        for keyword in keywords:
            if keyword in text:
                matched_keywords.append(keyword)

        if matched_keywords:
            score = calculate_score(matched_keywords)

            result = {
                "company": company,
                "signal_type": "hiring_pain",
                "pain_type": pain_type,
                "source_url": url,
                "matched_keywords": matched_keywords,
                "signal_score": score,
                "detected_at": datetime.utcnow().isoformat(),
                "reason": f"{pain_type} detected based on keywords"
            }

            results.append(result)

    return results
