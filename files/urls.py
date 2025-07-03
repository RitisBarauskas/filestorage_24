from django.urls import path

from files.views import index, item_by_category

app_name = 'files'

urlpatterns = [
    path('', index, name='index'),
    path('category/<int:category_id>/', item_by_category, name='item_by_category'),
]
