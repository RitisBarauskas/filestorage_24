from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('api-auth/', include('rest_framework.urls')),
    path('api/', include('api.urls'), name='api'),
    path('admin/', admin.site.urls),
    path('', include('files.urls'), name='files'),
    path('users/', include('users.urls'), name='users'),
]
