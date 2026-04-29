import sys
import os
from scraper import RedditScraper
from analyzer import PostAnalyzer
from generator import ReplyGenerator
from formatter import Formatter

def main():
    print("🔍 Starting Reddit Intelligence System...")
    
    # 1. Fetch Posts
    scraper = RedditScraper()
    try:
        print("📥 Fetching recent posts from subreddits...")
        posts = scraper.fetch_recent_posts(limit=10) # 10 per subreddit
        print(f"✅ Found {len(posts)} recent posts.")
    except Exception as e:
        print(f"❌ Error fetching posts: {e}")
        print("Check your Reddit API credentials in .env")
        sys.exit(1)

    # 2. Analyze & Filter
    analyzer = PostAnalyzer()
    generator = ReplyGenerator()
    
    shortlisted_data = []
    
    print("🧠 Analyzing posts and generating replies...")
    for post in posts:
        # Step 2 & 3: Classification & Filtering
        analysis = analyzer.analyze_post(post)
        
        if analyzer.should_keep(analysis):
            print(f"✨ Shortlisted: {post['title']} (ICP: {analysis['icp_fit']}, Pain: {analysis['pain_intensity']})")
            
            # Step 4: Reply Generation
            replies = generator.generate_replies(post)
            
            if replies:
                shortlisted_data.append({
                    "post": post,
                    "analysis": analysis,
                    "replies": replies
                })
        else:
            # Skip non-relevant posts
            pass

    # 5 & 6: Output & Delivery
    print(f"\n📊 Summary: {len(shortlisted_data)} posts shortlisted out of {len(posts)} total.")
    
    slack_output = Formatter.format_for_slack(shortlisted_data)
    md_output = Formatter.format_for_markdown(shortlisted_data)
    
    # Save to a file for review
    with open("intelligence_report.md", "w") as f:
        f.write(md_output)
    
    print("\n🚀 Slack-Ready Output:\n")
    print(slack_output)
    print("\n✅ Report saved to intelligence_report.md")

if __name__ == "__main__":
    main()
