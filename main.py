import os
from scraper.fetcher import fetch_page
from scraper.parser import extract_text
from preprocessing.clean_text import clean_text
from tokenizer.train import train_tokenizer

URL_FILE = "scraper/urls.txt"
RAW_DIR = "data/raw"
CLEAN_DIR = "data/cleaned"
VOCAB_DIR = "data/vocab"

os.makedirs(RAW_DIR, exist_ok=True)
os.makedirs(CLEAN_DIR, exist_ok=True)

clean_files = []

with open(URL_FILE) as f:
    urls = f.read().splitlines()

for i, url in enumerate(urls):
    html = fetch_page(url)
    if not html:
        continue

    raw_text = extract_text(html)
    clean = clean_text(raw_text)

    raw_path = f"{RAW_DIR}/text_{i}.txt"
    clean_path = f"{CLEAN_DIR}/text_{i}.txt"

    with open(raw_path, "w", encoding="utf-8") as f:
        f.write(raw_text)

    with open(clean_path, "w", encoding="utf-8") as f:
        f.write(clean)

    clean_files.append(clean_path)

train_tokenizer(clean_files, VOCAB_DIR)
