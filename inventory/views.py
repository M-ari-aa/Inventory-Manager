import json

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from .models import InventoryItem


def home(request):
    return render(request, 'inventory/index.html')


@require_POST
def create_item(request):

    try:
        data = json.loads(request.body)

    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse(
            {"success": False, "message": "Invalid JSON data."},
            status=400
        )

    if not isinstance(data, dict):
        return JsonResponse(
            {"success": False, "message": "Invalid request format."},
            status=400
        )

    name = data.get("name")
    quantity = data.get("quantity")

    if not isinstance(name, str):
        return JsonResponse(
            {"success": False, "message": "Item name is required."},
            status=400
        )

    name = name.strip()

    if not name:
        return JsonResponse(
            {"success": False, "message": "Item name cannot be empty."},
            status=400
        )

    if len(name) > 100:
        return JsonResponse(
            {"success": False, "message": "Item name cannot exceed 100 characters."},
            status=400
        )

    if type(quantity) is not int or quantity <= 0:
        return JsonResponse(
            {"success": False, "message": "Quantity must be a positive whole number."},
            status=400
        )

    item = InventoryItem.objects.create(
        name=name,
        quantity=quantity
    )

    return JsonResponse(
        {
            "success": True,
            "message": "Inventory item added successfully!",
            "item": {
                "id": item.id,
                "name": item.name,
                "quantity": item.quantity
            }
        },
        status=201
    )