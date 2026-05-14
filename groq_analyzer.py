import os
from groq import Groq
from config import setup_logger, GroqAnalysisError

logger = setup_logger("groq_analyzer")

def get_groq_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise GroqAnalysisError("GROQ_API_KEY not set in environment")
    return Groq(api_key=api_key)

def analyze_with_groq(video_data: dict) -> dict:
    logger.info("Sending data to Groq for SEO analysis")
    client = get_groq_client()

    prompt = f"""You are an expert YouTube SEO consultant. Analyze the following video metadata and return a detailed SEO report.

VIDEO METADATA:
- Title: {video_data['title']}
- Description: {video_data['description'][:500]}
- Tags: {', '.join(video_data['tags'][:20])}
- Views: {video_data['view_count']}
- Likes: {video_data['like_count']}
- Duration (seconds): {video_data['duration']}
- Channel: {video_data['channel']}

Provide your analysis in this EXACT format:

OVERALL_SCORE: [0-100]

TITLE_SCORE: [0-100]
TITLE_FEEDBACK: [2-3 sentences]

DESCRIPTION_SCORE: [0-100]
DESCRIPTION_FEEDBACK: [2-3 sentences]

TAGS_SCORE: [0-100]
TAGS_FEEDBACK: [2-3 sentences]

TOP_3_IMPROVEMENTS:
1. [specific actionable improvement]
2. [specific actionable improvement]
3. [specific actionable improvement]

SUGGESTED_TAGS: [5 new tag suggestions separated by commas]

SUGGESTED_TITLE: [one improved title suggestion]
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=800,
        )
        raw = response.choices[0].message.content
        return parse_groq_response(raw)
    except Exception as e:
        logger.error(f"Groq analysis failed: {e}")
        raise GroqAnalysisError(str(e))

def parse_groq_response(raw: str) -> dict:
    lines = raw.strip().split("\n")
    result = {
        "overall_score": 0,
        "title_score": 0, "title_feedback": "",
        "description_score": 0, "description_feedback": "",
        "tags_score": 0, "tags_feedback": "",
        "improvements": [],
        "suggested_tags": [],
        "suggested_title": "",
        "raw": raw,
    }
    improvements = []
    for line in lines:
        line = line.strip()
        if line.startswith("OVERALL_SCORE:"):
            result["overall_score"] = int(''.join(filter(str.isdigit, line.split(":",1)[1][:3])) or 0)
        elif line.startswith("TITLE_SCORE:"):
            result["title_score"] = int(''.join(filter(str.isdigit, line.split(":",1)[1][:3])) or 0)
        elif line.startswith("TITLE_FEEDBACK:"):
            result["title_feedback"] = line.split(":",1)[1].strip()
        elif line.startswith("DESCRIPTION_SCORE:"):
            result["description_score"] = int(''.join(filter(str.isdigit, line.split(":",1)[1][:3])) or 0)
        elif line.startswith("DESCRIPTION_FEEDBACK:"):
            result["description_feedback"] = line.split(":",1)[1].strip()
        elif line.startswith("TAGS_SCORE:"):
            result["tags_score"] = int(''.join(filter(str.isdigit, line.split(":",1)[1][:3])) or 0)
        elif line.startswith("TAGS_FEEDBACK:"):
            result["tags_feedback"] = line.split(":",1)[1].strip()
        elif line.startswith(("1.", "2.", "3.")):
            improvements.append(line[2:].strip())
        elif line.startswith("SUGGESTED_TAGS:"):
            result["suggested_tags"] = [t.strip() for t in line.split(":",1)[1].split(",")]
        elif line.startswith("SUGGESTED_TITLE:"):
            result["suggested_title"] = line.split(":",1)[1].strip()
    result["improvements"] = improvements
    return result