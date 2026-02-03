def clean_data(df):
    df = df.drop_duplicates()
    df["amount"] = df["amount"].fillna(0)
    return df

def aggregate_sales(df):
    result = df.groupby("category")["amount"].sum().reset_index()
    return result