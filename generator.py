import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

class ReplyGenerator:
    def __init__(self):
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    def generate_replies(self, post):
        prompt = f"""
        Generate 3 reply options for the following Reddit post. 
        The goal is to build credibility and engagement for a B2B sales AI product without being "salesy" or promotional.

        Post Title: {post['title']}
        Post Body: {post['body']}
        
        Guidelines for replies:
        - Sound human, thoughtful, and observant.
        - Do NOT promote any product.
        - Do NOT include links.
        - Add one clear, experienced insight.
        - Tone: observant, experienced, helpful.
        - Avoid generic "Great post!" filler.

        Generate three distinct options:
        1. A safe, helpful response: Empathetic and provides a standard but solid piece of advice.
        2. A sharper, contrarian insight: Challenges a common assumption or provides an unconventional perspective.
        3. A probing question: Asks a deep, insightful question that encourages the poster to think differently about their problem.

        Return the replies in the following JSON format:
        {{
            "safe_helpful": "...",
            "sharper_insight": "...",
            "probing_question": "..."
        }}
        """
        
        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    response_mime_type="application/json",
                )
            )
            return json.loads(response.text)
        except Exception as e:
            print(f"Error generating replies for post {post['id']}: {e}")
            return None

if __name__ == "__main__":
    # Test with a mock post
    generator = ReplyGenerator()
    mock_post = {
        "id": "test",
        "title": "How do you handle multi-threaded deals in enterprise sales?",
        "body": "I'm struggling to keep track of all stakeholders in my current $100k+ deals. Any advice on tools or processes?",
        "subreddit": "sales"
    }
    result = generator.generate_replies(mock_post)
    print(json.dumps(result, indent=2))
