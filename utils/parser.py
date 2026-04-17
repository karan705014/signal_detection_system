def clean_text(text):
    if not text:
        return ""

    # lowercase
    text = text.lower()

    # remove extra spaces
    text = text.replace("\n", " ")

    # remove double spaces
    text = " ".join(text.split())

    return text
