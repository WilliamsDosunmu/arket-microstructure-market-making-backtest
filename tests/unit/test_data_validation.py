import pandas as pd
import pytest
from market_making.data.validation import validate_event_frame
def test_valid_events():
    validate_event_frame(pd.DataFrame({'timestamp_ns':[1,2],'sequence':[1,2],'event_type':['add','trade']}))
def test_unsorted_events_rejected():
    df=pd.DataFrame({'timestamp_ns':[2,1],'sequence':[1,2],'event_type':['add','trade']})
    with pytest.raises(ValueError): validate_event_frame(df)
