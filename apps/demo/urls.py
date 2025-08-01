from django.urls import path
from .views import InfinitePostList

urlpatterns = [
    path("api/posts/", InfinitePostList.as_view(), name="infinite-posts"),
]