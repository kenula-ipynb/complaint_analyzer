from django.shortcuts import render
from .models import Complaint
from .ml import predict_category

def home(request):
    saved = False
    result = None

    if request.method == "POST":
        text = (request.POST.get("text") or "").strip()
        if text:
            category, confidence = predict_category(text)

            obj = Complaint.objects.create(
                text=text,
                predicted_category=category,
                confidence=confidence
            )

            saved = True
            result = {
                "category": obj.predicted_category,
                "confidence": obj.confidence,
            }

    return render(request, "home.html", {"saved": saved, "result": result})


def dashboard(request):
    recent = Complaint.objects.order_by("-created_at")[:20]
    return render(request, "dashboard.html", {"recent": recent})