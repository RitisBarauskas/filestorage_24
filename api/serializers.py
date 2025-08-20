from django.contrib.auth import get_user_model
from rest_framework.exceptions import ValidationError
from rest_framework.serializers import ModelSerializer

from files.models import Category, Tag, Metadata

User = get_user_model()


class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')
        read_only_fields = fields


class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name', 'slug')


class TagSerializer(ModelSerializer):
    class Meta:
        model = Tag
        fields = ('id', 'name', 'slug', 'color')


class MetadataReadSerializer(ModelSerializer):
    user = UserSerializer(read_only=True)
    category = CategorySerializer()
    tags = TagSerializer(many=True, read_only=True)
    class Meta:
        model = Metadata
        fields = ('id', 'name', 'category', 'is_public', 'user', 'tags', 'description')


class MetadataWriteSerializer(ModelSerializer):
    class Meta:
        model = Metadata
        fields = ('id', 'name', 'category', 'is_public', 'tags', 'description')

    def to_representation(self, instance):
        return MetadataReadSerializer(instance).data

    def validate_tags(self, value):
        if not value:
            raise ValidationError('Дайте хотя бы один тег.')
        return value
