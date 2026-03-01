import boto3
import subprocess
import json


REGION = "us-west-2"
MODEL_ID = "us.anthropic.claude-sonnet-4-5-20250929-v1:0"


def call_claude(prompt: str):
    bedrock = boto3.client(
        service_name="bedrock-runtime",
        region_name=REGION
    )

    try:
        response = bedrock.converse(
            modelId=MODEL_ID,
            messages=[{
                "role": "user",
                "content": [{"text": prompt}]
            }],
            inferenceConfig={
                "maxTokens": 2000,
                "temperature": 0.7
            }
        )

        return True, response["output"]["message"]["content"][0]["text"]

    except Exception as e:
        return False, str(e)


def execute_curl(url: str):
    try:
        result = subprocess.run(
            ["curl", "-s", url],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode == 0:
            return True, result.stdout
        return False, result.stderr

    except Exception as e:
        return False, str(e)


def generate_points_url(location: str):
    prompt = f"""
Generate ONLY the National Weather Service Points API URL for:
"{location}"

Format:
https://api.weather.gov/points/LAT,LON
"""

    success, response = call_claude(prompt)

    if not success:
        return False, response

    url = response.strip()
    if url.startswith("https://api.weather.gov/points/"):
        return True, url

    return False, f"Invalid URL generated: {url}"


def extract_forecast_url(points_json: str):
    try:
        data = json.loads(points_json)
        return True, data["properties"]["forecast"]
    except Exception as e:
        return False, str(e)


def summarize_weather(raw_json: str, location: str):
    prompt = f"""
Convert this NWS JSON forecast data into a structured summary
for "{location}". Include:
- Current conditions
- 2-3 day outlook
- Notable patterns
- Practical planning advice

Data:
{raw_json}
"""

    return call_claude(prompt)
