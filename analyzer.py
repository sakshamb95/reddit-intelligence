import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

class PostAnalyzer:
    def __init__(self):
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    def analyze_post(self, post):
        prompt = f"""
        Analyze the following Reddit post for its relevance to a B2B sales AI product.
        
        Post Title: {post['title']}
        Post Body: {post['body']}
        Subreddit: {post['subreddit']}
        
        Classify the post into one of these categories:
        - Buying Group
        - Qualification
        - Execution
        - Momentum
        - None
        
        Assign the following scores (1-5):
        - ICP Fit: How relevant this is to mid-market or enterprise B2B sales (1 = not relevant, 5 = highly relevant)
        - Pain Intensity: How strong the problem signal or "pain" is (1 = no pain, 5 = critical problem)
        
        Return the analysis in the following JSON format:
        {{
            "category": "Category Name",
            "icp_fit": 0,
            "pain_intensity": 0,
            "reasoning": "Brief explanation for the scores"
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
            print(f"Error analyzing post {post['id']}: {e}")
            return None

    def should_keep(self, analysis):
        if not analysis:
            return False
        return analysis.get("icp_fit", 0) >= 3 and analysis.get("pain_intensity", 0) >= 3

if __name__ == "__main__":
    # Test with a mock post
    analyzer = PostAnalyzer()
    mock_post = {
        "id": "test",
        "title": "How do you handle multi-threaded deals in enterprise sales?",
        "body": "I'm struggling to keep track of all stakeholders in my current $100k+ deals. Any advice on tools or processes?",
        "subreddit": "sales"
    }
    result = analyzer.analyze_post(mock_post)
    print(json.dumps(result, indent=2))
