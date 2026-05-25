import pandas as pd

from scripts.transformer import Transformer


def test_transform():

    df = pd.DataFrame({

        "price": [10, 20],

        "quantity": [2, 3]

    })

    transformer = Transformer()

    result = transformer.transform(df)

    assert "total_price" in result.columns

    assert result["total_price"].iloc[0] == 20
 