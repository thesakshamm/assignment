import pandas as pd
import re
import numpy as np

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


print(df_cleaned)