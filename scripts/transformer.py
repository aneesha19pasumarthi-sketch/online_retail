class Transformer:

    def transform(self, df):

        df = df.copy()

        if "price" in df.columns and "quantity" in df.columns:

            df["total_price"] = df["price"] * df["quantity"]

        else:

            raise ValueError("Required columns 'price' and 'quantity' not found")

        print("DataFrame transformed successfully")

        return df
 