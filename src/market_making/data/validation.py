import pandas as pd
def validate_event_frame(df: pd.DataFrame) -> None:
    required={'timestamp_ns','sequence','event_type'}
    if required-set(df.columns): raise ValueError(f'Missing columns: {sorted(required-set(df.columns))}')
    if df[['timestamp_ns','sequence']].isna().any().any(): raise ValueError('Null timestamp/sequence')
    if not df['timestamp_ns'].is_monotonic_increasing: raise ValueError('Events are not time-sorted')
    invalid=set(df.event_type.dropna().unique())-{'add','modify','cancel','trade'}
    if invalid: raise ValueError(f'Unsupported event types: {sorted(invalid)}')
