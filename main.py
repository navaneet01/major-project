source_sentences = [
    "Salama",         # Hello
    "Mambo vipi",     # What's up
    "Asante sana",    # Thank you very much
]

import openai

openai.api_key = "your_api_key_here"

def translate_to_english(text):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "Translate the following text to English."},
            {"role": "user", "content": text}
        ]
    )
    return response.choices[0].message['content'].strip()
    from gtts import gTTS
import os

def text_to_speech(text, filename):
    tts = gTTS(text)
    tts.save(filename)
import csv

dataset = []

for i, source in enumerate(source_sentences, start=1):
    english = translate_to_english(source)
    audio_filename = f"english_{i}.mp3"
    text_to_speech(english, audio_filename)
    
    dataset.append({
        "id": i,
        "source_text": source,
        "english_text": english,
        "english_audio": audio_filename
    })

# Save to CSV
with open("translated_dataset.csv", "w", newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=["id", "source_text", "english_text", "english_audio"])
    writer.writeheader()
    writer.writerows(dataset)


