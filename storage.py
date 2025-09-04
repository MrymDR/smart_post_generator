import pandas as pd
from datetime import datetime
import os

DATA_FILE = "data/posts.csv"

def save_caption(topic, tone, caption):
    if not os.path.exists("data"):
        os.makedirs("data")
    df = pd.DataFrame([{
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "topic": topic,
        "tone": tone,
        "caption": caption
    }])
    if os.path.exists(DATA_FILE):
        df.to_csv(DATA_FILE, mode="a", header=False, index=False)
    else:
        df.to_csv(DATA_FILE, index=False)
    print(f"Caption saved to {DATA_FILE}")