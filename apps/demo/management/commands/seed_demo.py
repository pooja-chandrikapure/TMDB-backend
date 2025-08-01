import random
import uuid
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from apps.demo.models import Post, Comment  # adjust if your import path differs

SAMPLE_POST_TEXTS = [
    "Just had a great day!",
    "Working on a cool project.",
    "Life is full of surprises.",
    "Here's something I learned today.",
    "Happy to share this update.",
    "Random thought of the day.",
    "Trying out new ideas.",
    "What’s your opinion on this?",
    "Sharing a quick tip.",
    "Feeling grateful today.",
]

SAMPLE_COMMENT_TEXTS = [
    "Nice!",
    "I agree.",
    "Can you elaborate?",
    "That's interesting.",
    "Thanks for sharing.",
    "Loved this.",
    "Good point.",
    "Didn't think of that.",
    "Exactly!",
    "Totally relatable.",
    "Great insight.",
    "Haha, true.",
    "This made my day.",
    "Hmm, curious.",
    "Well said.",
]


def random_sentence():
    # Build a slightly varied sentence by picking and combining samples
    return random.choice(SAMPLE_POST_TEXTS)


def random_comment():
    return random.choice(SAMPLE_COMMENT_TEXTS)


class Command(BaseCommand):
    help = "Seed the database with 100 posts each having 10 random comments."

    def handle(self, *args, **options):
        # Ensure at least 3 users exist or create them
        usernames = ["alice", "bob", "charlie"]
        users = []
        for uname in usernames:
            user, created = User.objects.get_or_create(username=uname)
            if created:
                # set unusable password so we don't need real ones
                user.set_password("password123")
                user.save()
            users.append(user)

        self.stdout.write(f"Using users: {', '.join(u.username for u in users)}")

        posts_created = 0
        comments_created = 0

        for i in range(100):
            author = random.choice(users)
            post_text = f"{random_sentence()} (post #{i+1})"
            post = Post.objects.create(text=post_text, user=author)
            posts_created += 1

            # create 10 random comments per post
            for j in range(10):
                commenter = random.choice(users)
                comment_text = random_comment()
                Comment.objects.create(text=comment_text, post=post, user=commenter)
                comments_created += 1

        self.stdout.write(self.style.SUCCESS(f"Seeded {posts_created} posts and {comments_created} comments."))
