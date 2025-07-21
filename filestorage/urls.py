from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('files.urls'), name='files'),
    path('users/', include('users.urls'), name='users'),
]
