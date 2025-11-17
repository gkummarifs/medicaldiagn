# import requests

##!----------------------------------------------------------
#*Below code applicable on if you you are using ,env file
#* As the API_KEY is stored here for security reasons

import os
OPENAI_API_KEY = os.getenv("API_KEY")

from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("API_KEY")
##!----------------------------------------------------------

# API_KEY = "euri-b00263cd7590893ea96f6b3dcd8c642255c0d975d9aa00c46187d25564839276"
# BASE_URL = "https://api.euron.one/api/v1/euri/chat/completions"

##*========================================================================================

##^ BELOW CODE SNIPPET WORKS AS EXCEPTED WITH LANGSERVE, THE CONMMENTED SNIPPETS ARE NO GOOD
import requests

# API_KEY = "euri-b00263cd7590893ea96f6b3dcd8c642255c0d975d9aa00c46187d25564839276"
BASE_URL = "https://api.euron.one/api/v1/euri/chat/completions"   # ✅ EXACT FROM EURI DOC

def euri_chat_completion(messages, model="gpt-4.1-nano", temperature=0.7, max_tokens=500):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens
    }

    #* ✅ DO NOT append /chat/completions anywhere else
    response = requests.post(BASE_URL, json=payload, headers=headers)

    data = response.json()

    if "choices" not in data:
        return data  # return full error so LangGraph displays it

    return data["choices"][0]["message"]["content"]

#*==================================================================================================

# def euri_chat_completion(messages, model="gpt-4.1-nano", temperature=0.7, max_tokens=1000):
#     url = f"{BASE_URL}/chat/completions"
#     headers = {
#         "Authorization": f"Bearer {API_KEY}",
#         "Content-Type": "application/json"
#     }
#     payload = {
#         "model": model,
#         "messages": messages,
#         "temperature": temperature,
#         "max_tokens": max_tokens
#     }
#     response = requests.post(url, headers=headers, json=payload)
#     return response.json()["choices"][0]["message"]["content"]
    
# def euri_chat_completion(messages, model="gpt-4.1-nano", temperature=0.7, max_tokens=1000):
#     url = f"{BASE_URL}/chat/completions"
#     headers = {
#         "Authorization": f"Bearer {API_KEY}",
#         "Content-Type": "application/json"
#     }
#     payload = {
#         "model": model,
#         "messages": messages,
#         "temperature": temperature,
#         "max_tokens": max_tokens
#     }
#     response = requests.post(url, headers=headers, json=payload)
#     data = response.json()

#     # SUCCESS path
#     if "choices" in data:
#         return data["choices"][0]["message"]["content"]

#     # ERROR path
#     if "error" in data:
#         return f"EURI API Error: {data['error']}"

#     # FALLBACK
#     return str(data)
    