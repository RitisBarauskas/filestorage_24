from django.shortcuts import get_object_or_404
from django.views.generic import ListView, DetailView

from files.models import Metadata, Category, Tag


class IndexView(ListView):
    model = Metadata
    template_name = 'files/index.html'
    context_object_name = 'items'

    def get_queryset(self):
        return Metadata.objects.filter(
            is_public=True,
        ).select_related(
            'category',
            'user',
        ).prefetch_related(
            'tags',
        )


class MetadataDetailView(DetailView):
    model = Metadata
    template_name = 'files/metadata_detail.html'
    context_object_name = 'item'
    queryset = Metadata.objects.filter(is_public=True)


class MetadataByCategoryView(ListView):
    model = Metadata
    template_name = 'files/category.html'
    context_object_name = 'items'
    _category = None

    def _load_category(self):
        if self._category is None:
            self._category = get_object_or_404(Category, pk=self.kwargs.get('category_id'))

    def get_queryset(self):
        self._load_category()

        return self._category.metadata.filter(is_public=True).select_related(
            'user',
        ).prefetch_related(
            'tags',
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        self._load_category()
        context['category'] = self._category
        return context


class MetadataByTagView(ListView):
    model = Metadata
    template_name = 'files/tag.html'
    context_object_name = 'items'
    _tag = None

    def _load_tag(self):
        if self._tag is None:
            self._tag = get_object_or_404(Tag, pk=self.kwargs.get('tag_id'))

    def get_queryset(self):
        self._load_tag()

        return self._tag.metadata.filter(is_public=True).select_related(
            'user',
            'category',
        ).prefetch_related(
            'tags',
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        self._load_tag()
        context['tag'] = self._tag
        return context
