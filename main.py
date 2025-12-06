import requests
import json


API_URL = "http://localhost:11434/api/chat"

payload = {
    "model": "gemma3:1b",
    "messages": [
        {"role": "user", "content": "서울의 3일 일정을 작성해줘"},
    ],
    "options": { 
        "num_predict":400,
        "temperature": 1.0,
        "top_p": 0.9
    },
    "stream": False
}

headers = {"Content-Type": "application/json"}
response = requests.post(API_URL, headers=headers, data=json.dumps(payload))
print("Response Status Code:", response.status_code)
print("Response JSON:", response.json())

# headers = {"Content-Type": "application/json", "Accept": "text/event-stream"}

# with requests.post(API_URL, headers=headers, json=payload, stream=True) as response:
#     for line in response.iter_lines():
#         if line:
#             line_str = line.decode('utf-8')
#             try:
#                 json_obj = json.loads(line_str)

#                 if 'message' in json_obj and 'content' in json_obj['message']:
#                     content = json_obj['message']['content']
#                     print(content, end='', flush=True)

#                 if json_obj.get('done', False):
#                     print("\n\n[완료]")
#                     break
#             except json.JSONDecodeError:
#                 continue