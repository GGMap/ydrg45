from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import FormData
from django.views.decorators.csrf import csrf_exempt
import json


def form_view(request):
    return render(request, "form.html")

@csrf_exempt
def save_form(request):
    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))

        obj = FormData.objects.create(data=data)

        return JsonResponse({
            "status": "ok",
            "id": obj.id
        })

    return JsonResponse({"status": "error"}, status=400)


def list_view(request):
    items = FormData.objects.all().order_by("-id")
    return render(request, "list.html", {"items": items})
