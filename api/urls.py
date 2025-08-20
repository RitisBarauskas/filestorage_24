from django.urls import path, include
from rest_framework.routers import DefaultRouter

from api.views import CategoryViewSet, TagViewSet, MetadataViewSet

router_v1 = DefaultRouter()
router_v1.register(r'categories', CategoryViewSet, basename='categories')
router_v1.register(r'tags', TagViewSet, basename='tags')
router_v1.register(r'metadata', MetadataViewSet, basename='metadata')

urlpatterns = [
    path('v1/', include(router_v1.urls)),
]
