from django.http import HttpResponse, Http404
from django.shortcuts import render

from files.database import DB
from files.constants import ITEMS_PER_PAGE


def index(request):
    """
    Render the index page.
    """
    metadata = DB['metadata']

    public_data = [
        item for item in metadata if item['is_public']
    ]

    return render(request, 'files/index.html', {'items': public_data})


def item_by_category(request, category_id):
    """
    Render items by category.
    """
    categories = DB['categories']
    category = next((cat for cat in categories if cat['id'] == category_id), None)

    if not category:
        raise Http404(f"Category with ID {category_id} does not exist.")

    metadata = DB['metadata']
    items = [
        item for item in metadata if item['category_id'] == category_id and item['is_public']
    ]

    return render(request, 'files/category.html', {'category': category, 'items': items})
