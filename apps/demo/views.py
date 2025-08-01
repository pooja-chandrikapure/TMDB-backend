# TODO There's certainly more than one way to do this task, so take your pick.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import CursorPagination
from django.db.models import Count
from django.db import transaction

from .models import Post, Comment
from .serializers import PostSerializer


class PostCursorPagination(CursorPagination):
    page_size = 10  # default
    ordering = "-timestamp"  # latest-first


class InfinitePostList(APIView):
    def get(self, request):
        paginator = PostCursorPagination()
        page_size = request.query_params.get("page_size")
        if page_size:
            try:
                paginator.page_size = min(max(int(page_size), 1), 50)
            except ValueError:
                pass  # fallback to default

        posts_qs = (
            Post.objects.all()
            .annotate(comment_count=Count("comments"))
            .select_related("user")
            .order_by("-timestamp")
        )

        page = paginator.paginate_queryset(posts_qs, request)
        if not page:
            return paginator.get_paginated_response([])

        post_ids = [p.id for p in page]

        comments_qs = (
            Comment.objects.filter(post_id__in=post_ids)
            .select_related("user")
            .order_by("-timestamp")
        )

        comments_map = {str(pid): [] for pid in post_ids}
        for c in comments_qs:
            key = str(c.post_id)
            if len(comments_map[key]) < 3:
                comments_map[key].append(c)
            if all(len(v) >= 3 for v in comments_map.values()):
                break

        serializer = PostSerializer(
            page, many=True, context={"comments_map": comments_map}
        )
        return paginator.get_paginated_response(serializer.data)
