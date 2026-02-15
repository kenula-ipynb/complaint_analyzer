from transformers import pipeline

_classifier = None

CANDIDATE_LABELS = [
    "Billing",
    "Delivery",
    "Technical Issue",
    "Customer Service",
    "Product Quality",
    "Other",
]

def get_classifier():
    global _classifier
    if _classifier is None:
        _classifier = pipeline(
            "zero-shot-classification",
            model="facebook/bart-large-mnli"
        )
    return _classifier

def predict_category(text: str):
    clf = get_classifier()
    result = clf(text, candidate_labels=CANDIDATE_LABELS)
    label = result["labels"][0]
    confidence = float(result["scores"][0])
    return label, confidence