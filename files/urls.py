from django.urls import path

from files.views import (
    IndexView,
    MetadataDetailView,
    MetadataByCategoryView,
    MetadataByTagView,
    PersonalMetadataView,
    MetadataByUserView,
)

app_name = 'files'

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('metadata/<int:pk>/', MetadataDetailView.as_view(), name='detail_metadata'),
    path('category/<int:category_id>/', MetadataByCategoryView.as_view(), name='item_by_category'),
    path('tags/<int:tag_id>/', MetadataByTagView.as_view(), name='item_by_tag'),
    path('profile/', PersonalMetadataView.as_view(), name='personal_metadata'),
    path('profile/<str:username>/metadata', MetadataByUserView.as_view(), name='metadata_by_user'),
]
