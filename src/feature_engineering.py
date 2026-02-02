import pandas as pd

def handle_outliers_iqr(df, cols):
    df = df.copy()
    for col in cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
        df[col] = df[col].clip(lower, upper)
    return df


def build_features(df):
    df = df.copy()

    # Fill NA
    df.fillna({
        'avg_payment_delay': 0,
        'total_failed_payments': 0,
        'avg_weekly_usage_hours': 0,
        'courses_completed': 0,
        'total_tickets': 0,
        'days_since_last_login': 999,
        'recent_ticket_days': 999
    }, inplace=True)

    # Account age
    df['signup_date'] = pd.to_datetime(df['signup_date'])
    df['account_age_days'] = (pd.Timestamp.today() - df['signup_date']).dt.days

    # Feature engineering
    df['payment_delay_flag'] = (
        (df['avg_payment_delay'] > 5) |
        (df['total_failed_payments'] >= 2)
    ).astype(int)

    df['low_usage_flag'] = (df['avg_weekly_usage_hours'] < 3).astype(int)

    df['support_intensity'] = df['total_tickets'] / (df['account_age_days'] + 1)

    # Outlier handling
    df = handle_outliers_iqr(
        df,
        ['days_since_last_login', 'support_intensity']
    )

    # Normalization
    df['login_inactivity_score'] = (
        df['days_since_last_login'] / df['days_since_last_login'].max()
    )

    df['support_intensity_score'] = (
        df['support_intensity'] / df['support_intensity'].max()
    )

    return df

if __name__ == "__main__":
    build_features()