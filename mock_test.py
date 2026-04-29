import json
from formatter import Formatter

def mock_test():
    print("🧪 Running Mock Test (No API keys required)...")
    
    mock_results = [
        {
            "post": {
                "subreddit": "sales",
                "title": "Struggling with multi-threading in enterprise deals",
                "url": "https://reddit.com/r/sales/comments/mock1",
                "id": "mock1"
            },
            "analysis": {
                "category": "Execution",
                "icp_fit": 5,
                "pain_intensity": 4,
                "reasoning": "Post describes a common enterprise sales struggle with multiple stakeholders, which is a perfect fit for our AI product."
            },
            "replies": {
                "safe_helpful": "Multi-threading is definitely the hardest part of enterprise sales. One thing that helps is mapping out the political landscape early and identifying your 'champion' vs just your 'point of contact'.",
                "sharper_insight": "Most people think multi-threading is about more meetings. It's actually about identifying the silent 'blockers' who never show up to the calls but have veto power.",
                "probing_question": "When you're mapping these stakeholders, how are you currently tracking their individual success metrics vs the overall project goals?"
            }
        },
        {
            "post": {
                "subreddit": "SaaS",
                "title": "How to scale outbound without sounding like a bot?",
                "url": "https://reddit.com/r/SaaS/comments/mock2",
                "id": "mock2"
            },
            "analysis": {
                "category": "Qualification",
                "icp_fit": 4,
                "pain_intensity": 5,
                "reasoning": "High pain around personalization at scale. Direct relevance to sales AI value prop."
            },
            "replies": {
                "safe_helpful": "The key is finding one non-generic hook. Even 2 minutes of research on a recent LinkedIn post can make a world of difference.",
                "sharper_insight": "Scaling outbound isn't a volume problem, it's a relevance problem. If your message fits their current quarter's priority, they won't care if it's automated.",
                "probing_question": "Are you finding that your response rates drop more at the top of the funnel or during the transition to a discovery call?"
            }
        }
    ]

    slack_output = Formatter.format_for_slack(mock_results)
    print("\n🚀 Mock Slack Output:\n")
    print(slack_output)
    
    print("\n✅ Mock test complete. To run with real data, set up your .env and run main.py.")

if __name__ == "__main__":
    mock_test()
