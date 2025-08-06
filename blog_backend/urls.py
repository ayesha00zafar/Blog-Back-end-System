from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('blog.urls')),       # Post & Comment APIs
    path('api/auth/', include('users.urls')), # JWT login
]

