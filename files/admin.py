from django.contrib import admin

from files.models import Category, Tag, Metadata


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('name',)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('name',)


@admin.register(Metadata)
class MetadataAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'is_public', 'user', 'description', 'id')
    search_fields = ('name', 'category__name', 'user__username', 'description')
    list_filter = ('category', 'is_public', 'user')
    ordering = ('name',)

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('category', 'user')
