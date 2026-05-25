class Loader:
 
    def load(self, df, table_name, engine, if_exists="replace"):
 
        df.to_sql(
            table_name,
            engine,
            if_exists=if_exists,
            index=False
        )
        print(f"{table_name} loaded successfully ({if_exists})")
        return True
 