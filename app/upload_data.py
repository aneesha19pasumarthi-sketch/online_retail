import os
from pathlib import Path
import pandas as pd
import streamlit as st
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError

ROOT = Path(__file__).resolve().parents[1]

DATABASE_URL = os.getenv(
    'DATABASE_URL',
    'postgresql+psycopg2://postgres:Aneesha%401234@localhost:5432/online_retail_db'
)

TABLE_CHOICES = [
    'customers',
    'products',
    'orders',
    'order_items',
]


def get_engine() -> create_engine:
    return create_engine(DATABASE_URL)


def validate_dataframe(df: pd.DataFrame) -> None:
    if df is None or df.empty:
        raise ValueError('The uploaded CSV is empty or invalid.')

    if df.isna().all(axis=None):
        raise ValueError('The uploaded file contains only missing values.')

    if df.shape[1] == 0:
        raise ValueError('The uploaded file has no columns.')

    if df.duplicated().any():
        st.warning('Duplicate rows were found. They will be removed before load.')


def transform_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates()
    df = df.fillna('Unknown')
    return df


def upload_dataframe(df: pd.DataFrame, table_name: str, if_exists: str = 'replace') -> None:
    engine = get_engine()
    df.to_sql(
        table_name,
        engine,
        if_exists=if_exists,
        index=False,
        method='multi',
    )


def main() -> None:
    st.set_page_config(
        page_title='Upload Retail Data',
        page_icon='📤',
        layout='wide',
    )

    st.title('Online Retail Data Upload')
    st.markdown(
        'Upload a CSV file and load it into the PostgreSQL `online_retail_db` database. '
        'If you need a different database connection, set the `DATABASE_URL` environment variable.'
    )

    uploaded_file = st.file_uploader('Choose a CSV file', type=['csv'])
    target_table = st.selectbox('Target table', TABLE_CHOICES)
    if_exists_choice = st.radio(
        'Load mode',
        ('Replace table', 'Append rows'),
        index=0,
        help='Replace will recreate the selected table. Append will add rows to it.',
    )
    if_exists = 'append' if if_exists_choice == 'Append rows' else 'replace'

    if uploaded_file is None:
        st.info('Upload a CSV file to preview and load data.')
        return

    try:
        df = pd.read_csv(uploaded_file)
    except Exception as exc:
        st.error(f'Unable to read CSV file: {exc}')
        return

    with st.expander('Preview uploaded data', expanded=True):
        st.dataframe(df.head(20))
        st.write('Rows:', len(df), 'Columns:', len(df.columns))

    if st.button('Validate and upload'):
        try:
            validate_dataframe(df)
            transformed_df = transform_dataframe(df)
            upload_dataframe(transformed_df, target_table, if_exists=if_exists)
            st.success(
                f'Successfully loaded {len(transformed_df)} rows into `{target_table}`.'
            )
        except ValueError as exc:
            st.error(str(exc))
        except SQLAlchemyError as exc:
            st.error('Database error: ' + str(exc))
        except Exception as exc:
            st.error('Unexpected error: ' + str(exc))


if __name__ == '__main__':
    main()
