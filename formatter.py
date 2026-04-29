class Formatter:
    @staticmethod
    def format_for_slack(results):
        """
        Formats the results into a structured list suitable for Slack or review.
        """
        if not results:
            return "No high-intent posts found in this run."

        output = "🚀 *Reddit Intelligence Digest*\n\n"
        for item in results:
            post = item['post']
            analysis = item['analysis']
            replies = item['replies']

            output += f"---"
            output += f"*Subreddit:* r/{post['subreddit']}\n"
            output += f"*Title:* {post['title']}\n"
            output += f"*URL:* {post['url']}\n"
            output += f"*Category:* {analysis['category']}\n"
            output += f"*ICP Fit:* {analysis['icp_fit']}/5 | *Pain Intensity:* {analysis['pain_intensity']}/5\n"
            output += f"*Reasoning:* {analysis['reasoning']}\n\n"
            
            output += "*Suggested Replies:*\n"
            output += f"1️⃣ *Safe/Helpful:* {replies['safe_helpful']}\n\n"
            output += f"2️⃣ *Sharper Insight:* {replies['sharper_insight']}\n\n"
            output += f"3️⃣ *Probing Question:* {replies['probing_question']}\n\n"
            output += "\n"

        return output

    @staticmethod
    def format_for_markdown(results):
        """
        Formats the results into a clean Markdown table/list.
        """
        if not results:
            return "No high-intent posts found."

        md = "# Reddit Intelligence Report\n\n"
        for item in results:
            post = item['post']
            analysis = item['analysis']
            replies = item['replies']

            md += f"## {post['title']}\n"
            md += f"- **Subreddit**: r/{post['subreddit']}\n"
            md += f"- **URL**: [Link]({post['url']})\n"
            md += f"- **Category**: {analysis['category']}\n"
            md += f"- **ICP Fit**: {analysis['icp_fit']} | **Pain**: {analysis['pain_intensity']}\n"
            md += f"- **Reasoning**: {analysis['reasoning']}\n\n"
            
            md += "### Suggested Replies\n"
            md += f"| Type | Suggestion |\n"
            md += f"| :--- | :--- |\n"
            md += f"| Safe Helpful | {replies['safe_helpful']} |\n"
            md += f"| Sharper Insight | {replies['sharper_insight']} |\n"
            md += f"| Probing Question | {replies['probing_question']} |\n\n"
            md += "---\n\n"
        
        return md
