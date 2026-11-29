import pandas as pd
import re
import numpy as np
import nltk
from nltk.tokenize import word_tokenize
import string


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

