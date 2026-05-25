import pandas as pd
 
class Extractor:
 
    def extract_csv(self, file_path):
 
        df = pd.read_csv(file_path)
        print(f"{file_path} extracted successfully")
        return df