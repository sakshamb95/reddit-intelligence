import praw
import os
from dotenv import load_dotenv

load_dotenv()

class RedditScraper:
    def __init__(self):
        self.reddit = praw.Reddit(
            client_id=os.getenv("REDDIT_CLIENT_ID"),
            client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
            user_agent=os.getenv("REDDIT_USER_AGENT")
        )
        self.subreddits = ["sales", "startups", "revops", "SaaS"]

    def fetch_recent_posts(self, limit=10):
        posts = []
        for sub_name in self.subreddits:
            subreddit = self.reddit.subreddit(sub_name)
            for post in subreddit.new(limit=limit):
                posts.append({
                    "id": post.id,
                    "title": post.title,
                    "body": post.selftext,
                    "subreddit": sub_name,
                    "score": post.score,
                    "num_comments": post.num_comments,
                    "url": post.url,
                    "created_utc": post.created_utc
                })
        return posts

if __name__ == "__main__":
    # Test the scraper
    scraper = RedditScraper()
    try:
        recent_posts = scraper.fetch_recent_posts(limit=2)
        for p in recent_posts:
            print(f"[{p['subreddit']}] {p['title']}")
    except Exception as e:
        print(f"Error fetching posts: {e}")
        print("Note: Make sure your .env file is set up with valid credentials.")
