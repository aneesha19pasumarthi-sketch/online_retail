import argparse
import os
from typing import Any, Dict, List, Optional

import pandas as pd
import requests
from pandas import json_normalize
from requests.exceptions import RequestException

from scripts.loader import Loader
from scripts.database import engine


API_BASE_URL = os.getenv('RETAIL_API_BASE_URL', 'https://api.example.com')
API_TIMEOUT = int(os.getenv('RETAIL_API_TIMEOUT', '10'))

RESOURCE_MAP = {
    'customers': '/customers',
    'products': '/products',
    'orders': '/orders',
    'order_items': '/order_items',
}


def fetch_json(path: str, params: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
    url = API_BASE_URL.rstrip('/') + path
    try:
        response = requests.get(url, params=params or {}, timeout=API_TIMEOUT)
        response.raise_for_status()
        payload = response.json()

        if isinstance(payload, dict) and 'data' in payload:
            return payload['data']
        if isinstance(payload, list):
            return payload

        raise ValueError('Unexpected API format: expected list or {data: [...]}.')
    except RequestException as exc:
        raise RuntimeError(f'Failed to fetch {url}: {exc}') from exc


def normalize_records(records: List[Dict[str, Any]]) -> pd.DataFrame:
    if not records:
        return pd.DataFrame()

    df = json_normalize(records)
    return df


def save_dataframe_to_csv(df: pd.DataFrame, output_path: str) -> None:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f'Wrote {len(df)} rows to {output_path}')


def load_dataframe_to_db(df: pd.DataFrame, table_name: str, if_exists: str = 'replace') -> None:
    loader = Loader()
    loader.load(df, table_name, engine, if_exists=if_exists)
    print(f'Loaded {len(df)} rows into database table {table_name} ({if_exists})')


def ingest_resource(resource_name: str, output_dir: str, load_db: bool, append: bool) -> None:
    if resource_name not in RESOURCE_MAP:
        raise ValueError(f'Unknown resource {resource_name}')

    records = fetch_json(RESOURCE_MAP[resource_name])
    df = normalize_records(records)

    if df.empty:
        print(f'No records found for {resource_name}.')
        return

    output_path = os.path.join(output_dir, f'{resource_name}.csv')
    save_dataframe_to_csv(df, output_path)

    if load_db:
        if_exists = 'append' if append else 'replace'
        load_dataframe_to_db(df, resource_name, if_exists=if_exists)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description='Ingest retail data from an API.')
    parser.add_argument(
        '--resource',
        choices=list(RESOURCE_MAP),
        help='Only ingest the specified resource.',
    )
    parser.add_argument(
        '--output-dir',
        default='data',
        help='Directory to write CSV files.',
    )
    parser.add_argument(
        '--load-db',
        action='store_true',
        help='Also load ingested data into the configured database.',
    )
    parser.add_argument(
        '--append',
        action='store_true',
        help='Append rows when loading into the database instead of replacing the table.',
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    resources = [args.resource] if args.resource else list(RESOURCE_MAP)

    for resource_name in resources:
        print(f'Ingesting {resource_name}...')
        ingest_resource(resource_name, args.output_dir, args.load_db, args.append)


if __name__ == '__main__':
    main()
