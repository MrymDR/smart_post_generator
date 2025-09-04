from groq import Groq

from config import GROK_API_KEY
client = Groq(api_key=GROK_API_KEY)


def generate_caption(topic, tone):
   prompt=f"Write a short {tone} caption about {topic} for social media"
   response = client.chat.completions.create(
      model="llama3-8b-8192", 
      messages=[{"role":"user","content":prompt}],
      temperature=0.7,
      max_tokens=200
   )
   return response.choices[0].message.content.strip()