def clean_data(df):
    df = df.drop_duplicates()

    # Forward-fill is a safe default for many chronological football datasets.
    df = df.ffill()

    numeric_candidates = [
        'age',
        'market_value',
        'goals',
        'assists',
        'minutes_played',
        'yellow_cards',
        'red_cards',
        'games_played',
        'matches',
    ]

    for col in numeric_candidates:
        if col in df.columns:
            if col == 'market_value':
                cleaned = (
                    df[col]
                    .astype(str)
                    .str.replace('€', '', regex=False)
                    .str.replace(',', '', regex=False)
                )
                df[col] = cleaned
            df[col] = df[col].astype(str).str.replace(',', '', regex=False)
            df[col] = df[col].replace({'nan': None, 'None': None, '': None})
            df[col] = df[col].astype(float)

    if 'age' in df.columns:
        df['age'] = df['age'].round().astype('Int64')

    return df

def handle_outliers(df, column):
    if column not in df.columns:
        return df

    numeric_col = df[column].dropna()
    if numeric_col.empty:
        return df

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    df = df[(df[column] >= (Q1 - 1.5 * IQR)) & (df[column] <= (Q3 + 1.5 * IQR))]
    
    return df

def preprocess_player_data(df):
    df = clean_data(df)
    if 'market_value' in df.columns:
        df = handle_outliers(df, 'market_value')
    return df