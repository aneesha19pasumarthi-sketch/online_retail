class Validator:
    def validate(self, df):
        if df is None:
            raise Exception("DataFrame is None")
        if df.empty:
            raise Exception("DataFrame is empty")
        print("DataFrame validation successful")
        return True