import pandas as pd
import re
import numpy as np
import nltk
from nltk.tokenize import word_tokenize
import string
import os
from collections import Counter


nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)

df = pd.read_json('data/support_tickets.json')
df_cleaned = df.drop_duplicates(subset=['ticket_id'], keep='first').copy()


def clean_query(text):
    if pd.isna(text):
        return np.nan
    text_str = str(text)
    text_str = re.sub(r'<[^>]*>', '', text_str)
    text_str = text_str.strip()
    return text_str if text_str != '' else np.nan

df_cleaned['query'] = df_cleaned['query'].apply(clean_query)
df_cleaned = df_cleaned.dropna(subset=['query'])




STOP_WORDS = {"the", "is", "on", "and", "do", "i", "my", "to", "from", "or", "can", "how", "what", "after"}

def preprocess_text(text):
    if not isinstance(text, str):
        return []
    
    text_lower = text.lower()
    tokens = word_tokenize(text_lower)
    
    processed_tokens = [
        word for word in tokens 
        if word not in string.punctuation and word not in STOP_WORDS
    ]
    return processed_tokens


df_cleaned['processed_query'] = df_cleaned['query'].apply(preprocess_text)
print(df_cleaned[['ticket_id', 'query', 'processed_query']])



def analyze_tickets(cleaned_df):
    
    category_counts = cleaned_df['category'].value_counts().to_dict()
    print("Ticket Count Per Category")
    for category, count in category_counts.items():
        print(f"{category}: {count}")
    

    all_words = []
    for tokens in cleaned_df['processed_query']:
        if isinstance(tokens, list):
            all_words.extend(tokens)
            
    word_freq = Counter(all_words)
    top_5_keywords = word_freq.most_common(5)
    
    print("\nTop 5 Most Frequent Keywords")
    for word, freq in top_5_keywords:
        print(f"{word}: {freq}")
        

    os.makedirs('data', exist_ok=True)
    cleaned_df.to_json('data/cleaned_tickets.json', orient='records', indent=4)
    print("\nexported")


analyze_tickets(df_cleaned)