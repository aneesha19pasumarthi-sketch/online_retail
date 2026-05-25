from scripts.extractor import Extractor

from scripts.transformer import Transformer

from scripts.loader import Loader

from scripts.validator import Validator

from scripts.database import engine


def run_etl():

    extractor = Extractor()

    validator = Validator()

    transformer = Transformer()

    loader = Loader()

    files = {

        "customers": "data/customers.csv",

        "products": "data/products.csv",

        "orders": "data/orders.csv",

        "order_items": "data/order_items.csv"

    }

    for table_name, file_path in files.items():

        print(f"Processing: {table_name} -> {file_path}")

        df = extractor.extract_csv(file_path)

        validator.validate(df)

    

        if "price" in df.columns and "quantity" in df.columns:

            transformed_df = transformer.transform(df)

        else:

            transformed_df = df

        loader.load(transformed_df, table_name, engine)

    print("\nETL process completed successfully")

    return True
  
 