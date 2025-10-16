from fastapi import FastAPI, HTTPException
from datetime import datetime, timezone
import httpx

app = FastAPI()


"""
Endpoint to retrieve user profile information along with a random cat fact.
This endpoint fetches a random cat fact from the "https://catfact.ninja/fact" API
and combines it with user profile information to return a structured JSON response.
Returns:
    dict: A JSON object containing the following fields:
        - status (str): The status of the request, always "success".
        - user (dict): A dictionary containing user details:
            - email (str): The user's email address.
            - name (str): The user's name.
            - stack (str): The user's technology stack.
        - timestamp (str): The current UTC timestamp in ISO 8601 format.
        - fact (str): A random cat fact retrieved from the external API.
Raises:
    HTTPException: If the external API is unreachable or returns an error (status code 404).
    HTTPException: If the required "fact" field is missing in the API response (status code 404).
"""
@app.get('/me', status_code=200)
async def get_profile():
    utc_now = datetime.now(timezone.utc)
    iso_8601_utc_time = utc_now.isoformat(timespec='milliseconds').replace('+00:00', 'Z')
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get("https://catfact.ninja/fact")
            response.raise_for_status()
            json_response_to_dict = dict(response.json())

            if not json_response_to_dict.get("fact"):
                raise KeyError
            payload = {
                "status": "success",
                "user": {
                    "email": "bugfix.exe@gmail.com",
                    "name": "Muhammad Hasim",
                    "stack": "Python/FastAPI",
                },
                "timestamp": str(iso_8601_utc_time),
                "fact": json_response_to_dict.get("fact"),
            }
            return payload
    except (httpx.RequestError, httpx.HTTPStatusError):
        raise HTTPException(status_code=404, detail="Unable to access API")
    except KeyError:
        raise HTTPException(status_code=404, detail = "required API field not found in response")