# TODO There's certainly more than one way to do this task, so take your pick.
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Post, Comment


class CommentSerializer(serializers.ModelSerializer):
    author_username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = Comment
        fields = ["id", "text", "timestamp", "author_username"]


class PostSerializer(serializers.ModelSerializer):
    author_username = serializers.CharField(source="user.username", read_only=True)
    comment_count = serializers.IntegerField(read_only=True)
    comments = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = [
            "id",
            "text",
            "timestamp",
            "author_username",
            "comment_count",
            "comments",
        ]

    def get_comments(self, post):
        comments_map = self.context.get("comments_map", {})
        comments = comments_map.get(str(post.id), [])
        return CommentSerializer(comments, many=True).data
