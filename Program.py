from fastapi import FastAPI
from pathlib import Path
import random, json

app = FastAPI()

quotes = Path("Quotes.json")

with open(quotes, "r", encoding="utf-8") as f:
    quotes = json.load(f)

@app.get("/")
def root():
    return {"message": "Welcome to the kafka Quotes API! Visit /quote to get a random quote."}

@app.get("/quote")
def get_quote():
    return {"quote": random.choice(quotes)}

@app.get("/quote/short")
def get_short_quote():
    max_len = 90
    q_filtered = [quote for quote in quotes if len(quote) <= max_len]

    if not q_filtered:
        return {"ERROR": "No quotes under that legth"}

    return {"quote": random.choice(q_filtered)}
