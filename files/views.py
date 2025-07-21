from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import Http404
from django.shortcuts import get_object_or_404
from django.views.generic import ListView, DetailView

from files.models import Metadata, Category, Tag


User = get_user_model()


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


class MetadataByUserView(ListView, LoginRequiredMixin):
    model = Metadata
    template_name = 'files/metadata_by_user.html'
    context_object_name = 'items'
    _user = None

    def _load_user(self):
        if self._user is None:
            self._user = User.objects.filter(username=self.kwargs.get('username')).first()

    def get_queryset(self):
        self._load_user()
        if not self._user:
            raise Http404()

        queryset = self._user.metadata.select_related(
            'category',
        ).prefetch_related(
            'tags',
        )

        if self._user != self.request.user:
            queryset = queryset.filter(is_public=True)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        self._load_user()
        context['meta_user'] = self._user
        return context


class PersonalMetadataView(LoginRequiredMixin, ListView):
    model = Metadata
    template_name = 'files/personal_metadata.html'
    context_object_name = 'items'

    def get_queryset(self):
        return Metadata.objects.filter(
            user=self.request.user,
        ).select_related(
            'category',
        ).prefetch_related(
            'tags',
        )
