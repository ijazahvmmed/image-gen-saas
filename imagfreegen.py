import requests

api_key = "infip-a2cf8547"
url = "https://api.infip.pro/v1/images/generations"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

payload = {
    "model": "img4",
    "prompt": "A cinematic, realistic photo of a couple running barefoot together in a lush green garden. The woman, with long wavy dark brown hair, wears a light blue oversized cotton shirt and off-white loose trousers, barefoot toes pressing into fresh grass. The man has short curly black hair, smiling joyfully at her while wearing a beige long-sleeve linen shirt with rolled sleeves and black loose trousers. Both are holding hands, captured from behind at mid-ground, running across a slightly uneven fresh green lawn with soft highlights from diffused daylight. The background shows thick foliage with deep and light green leaves, overlapping branches, and two white stone garden pots near a hedge. The overcast sky is partially visible with muted off-white tones. Warm, natural color grading with soft focus on foliage, minimal grain, and a slight motion blur on feet to convey movement. Romantic, spontaneous, and intimate mood.",
    "n": 1,
    "size": "1024x1024"
}

response = requests.post(url, headers=headers, json=payload)

if response.status_code == 200:
    print(response.json())
else:
    print(f"Error: {response.status_code}", response.text)