from pathlib import Path
import pandas as pd
REQUIRED={'timestamp_ns','sequence','event_type'}
def load_events(path: str | Path) -> pd.DataFrame:
    df=pd.read_parquet(path) if str(path).endswith('.parquet') else pd.read_csv(path)
    missing=REQUIRED-set(df.columns)
    if missing: raise ValueError(f'Missing columns: {sorted(missing)}')
    return df.sort_values(['timestamp_ns','sequence'],kind='stable').reset_index(drop=True)
