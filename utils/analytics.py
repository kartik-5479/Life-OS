def get_total_screen_time(df):
    return df["Minutes_Used"].sum()

def get_most_used_app(df):
    app = df.groupby("App_Name")["Minutes_Used"].sum().idxmax()
    return app

def get_daily_screen_time(df):
    daily_data = df.groupby("Date")["Minutes_Used"].sum()
    return daily_data

def get_category_summary(df):
    summary = (
        df.groupby("Category")["Minutes_Used"]
        .sum()
        .reset_index()
    )

    return summary.to_string(index=False)