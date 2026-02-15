from google import genai
from PIL import Image
import json

# Configure client
client = genai.Client(api_key="AIzaSyDdF3hGkpGX7HfN8OsXaT_65p87B07b27Y")


def analyze_food_image(image_path):
    try:

        # Open image
        image = Image.open(image_path)

        prompt = """
You are a food safety inspector AI.

Analyze this image and return JSON only:

{
    "food_name": "",
    "is_food": true,
    "safe_to_eat": true,
    "confidence": number,
    "risk_level": "Low/Medium/High",
    "reason": ""
}
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash",  # flash is faster & better quota
            contents=[prompt, image],
            config={
                "response_mime_type": "application/json"
            }
        )

        # Convert to Python dict
        result = json.loads(response.text)

        return result

    except Exception as e:
        return {
            "food_name": "unknown",
            "is_food": False,
            "safe_to_eat": False,
            "confidence": 0,
            "risk_level": "Unknown",
            "reason": str(e)
        }


if __name__ == "__main__":

    result = analyze_food_image(
        r"C:\Users\om\Desktop\LLM ORIENTED\Svalambh\data\raw\caulifl.jpg"
    )

    print(json.dumps(result, indent=4))

