from django.contrib.auth import get_user_model
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from api.serializers import MetadataWriteSerializer, CategorySerializer, TagSerializer, MetadataReadSerializer
from api.permissions import IsOwnerOrReadOnly
from files.models import Category, Tag, Metadata


User = get_user_model()


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class TagViewSet(ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer


class MetadataViewSet(ModelViewSet):
    queryset = Metadata.objects.select_related(
        'user', 'category'
    ).prefetch_related(
        'tags'
    ).filter(
        is_public=True,
    )
    permission_classes = (IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly)

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return MetadataWriteSerializer
        return MetadataReadSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def create(self, request, *args, **kwargs):
        print('Hello, world!')
        return super().create(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
