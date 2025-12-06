import requests

api_url = "https://api-inference.huggingface.co/models/distilbert-base-uncased"

headers = {
    "Authorization":"hf_pJlBcODYNAGGrHYSWCqoYziRUuXgfSNWkCo"

}
text = "I love using Hugging Face models!"

response = requests.post(api_url, headers=headers, json={"inputs": text})

if response.status_code == 200:
    classification = response.json()
    print("Predicted label:", classification[0]['label'])

else:
    print("Error:", {response.status_code})