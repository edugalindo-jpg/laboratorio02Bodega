from django.contrib import admin
from django.urls import path, include

from core import views as core_views
from store import urls as store_urls

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", core_views.home, name="home"),
    path("store/", include("store.urls")),
]

urlpatterns += [
    path("api/", include((store_urls.api_patterns, "store"), namespace="store_api")),
]
