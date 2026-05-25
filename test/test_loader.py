import pandas as pd

from scripts.loader import Loader

from scripts.database import engine

def test_loader():

    loader = Loader()

    df = pd.DataFrame({

        "id": [1, 2],

        "name": ["A", "B"]

    })

    result = loader.load(df, "test_table", engine)

    assert result is True
 