import argparse
import os

import pandas as pd
from sqlalchemy import text
from sqlalchemy.engine import Engine
from sqlalchemy.exc import SQLAlchemyError

from scripts.database import engine


def ensure_fact_table(engine: Engine) -> None:
    create_sql = text(
        '''
        CREATE TABLE IF NOT EXISTS fact_sales (
            sale_id SERIAL PRIMARY KEY,
            order_id INT,
            customer_id INT,
            product_id INT,
            quantity INT,
            subtotal NUMERIC(10,2),
            total_amount NUMERIC(10,2),
            order_date DATE
        );
        '''
    )
    with engine.connect() as connection:
        connection.execute(create_sql)
        connection.commit()


def build_fact_sales(engine: Engine) -> pd.DataFrame:
    query = '''
        SELECT
            oi.order_item_id AS order_item_id,
            oi.order_id,
            o.customer_id,
            oi.product_id,
            oi.quantity,
            oi.subtotal,
            o.total_amount,
            o.order_date
        FROM order_items oi
        JOIN orders o ON oi.order_id = o.order_id
        ORDER BY oi.order_item_id;
    '''
    df = pd.read_sql(query, engine)
    if df.empty:
        raise ValueError('No fact sales records were generated from source tables.')

    df = df.drop_duplicates()
    df = df.fillna(value={
        'quantity': 0,
        'subtotal': 0.0,
        'total_amount': 0.0,
        'order_date': pd.NaT,
    })
    return df


def load_fact_sales(engine: Engine, df: pd.DataFrame, if_exists: str = 'replace') -> None:
    df.to_sql('fact_sales', engine, if_exists=if_exists, index=False, method='multi')
    print(f'Loaded {len(df)} rows into fact_sales ({if_exists}).')


def save_fact_sales_csv(df: pd.DataFrame, output_path: str) -> None:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f'Wrote {len(df)} rows to {output_path}')


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description='Build and load the sales warehouse fact table.')
    parser.add_argument(
        '--output-csv',
        default=None,
        help='Optional path to write the fact_sales dataset as CSV.',
    )
    parser.add_argument(
        '--append',
        action='store_true',
        help='Append rows into fact_sales instead of replacing the table.',
    )
    parser.add_argument(
        '--skip-db-load',
        action='store_true',
        help='Build the fact table dataset without loading it into the database.',
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    ensure_fact_table(engine)

    try:
        df = build_fact_sales(engine)
    except Exception as exc:
        raise SystemExit(f'Unable to build fact_sales dataset: {exc}')

    if args.output_csv:
        save_fact_sales_csv(df, args.output_csv)

    if not args.skip_db_load:
        load_mode = 'append' if args.append else 'replace'
        try:
            load_fact_sales(engine, df, if_exists=load_mode)
        except SQLAlchemyError as exc:
            raise SystemExit(f'Failed to load fact_sales into database: {exc}')


if __name__ == '__main__':
    main()
