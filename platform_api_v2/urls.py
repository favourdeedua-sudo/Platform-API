from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from platform_api_v2.views import PostViewSets


router = routers .DefaultRouter()
router.register("Posts", PostViewSets)

urlpatterns = [
     path('admin/', admin.site.urls),
     path('', include(router.urls)),
]