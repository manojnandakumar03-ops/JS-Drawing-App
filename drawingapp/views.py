import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Drawing
def home(request):
    drawings = Drawing.objects.order_by("-created_at")[:10]
    return render(request, "drawingapp/index.html", {"drawings": drawings})
@require_POST
def save_drawing(request):
    try:
        payload = json.loads(request.body)
        title = payload.get("title", "My Drawing")[:100]
        data = payload.get("data", [])
        if not isinstance(data, list):
            return JsonResponse({"error":"Drawing data must be a list."}, status=400)
        drawing = Drawing.objects.create(title=title, data=data)
        return JsonResponse({"success":True, "id":drawing.id})
    except (json.JSONDecodeError, TypeError):
        return JsonResponse({"error":"Invalid JSON."}, status=400)
def load_drawing(request, drawing_id):
    try:
        drawing = Drawing.objects.get(pk=drawing_id)
        return JsonResponse({"id":drawing.id, "title":drawing.title, "data":drawing.data})
    except Drawing.DoesNotExist:
        return JsonResponse({"error":"Drawing not found."}, status=404)
