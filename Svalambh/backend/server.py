from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
import io
import json
from google import genai

# configure Gemini
client = genai.Client(api_key="AIzaSyDdF3hGkpGX7HfN8OsXaT_65p87B07b27Y")


app = FastAPI()

# allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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


@app.post("/analyze")
async def analyze_image(file: UploadFile = File(...)):
    try:

        contents = await file.read()
        image = Image.open(io.BytesIO(contents))

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[prompt, image],
            config={"response_mime_type": "application/json"}
        )

        return json.loads(response.text)

    except Exception as e:
        return {"error": str(e)}
