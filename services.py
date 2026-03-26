import pandas as pd

class CSVService:
    def __init__(self, file_path: str):
        try:
            self.df = pd.read_csv(file_path)
            self.df.fillna("", inplace=True)  # handle null values
        except Exception as e:
            raise Exception(f"Error loading CSV: {e}")

    def get_all_data(self):
        return self.df.to_dict(orient="records")

    def get_by_id(self, student_id: int):
        result = self.df[self.df["StudentID"] == student_id]
        if result.empty:
            
            return None
        return result.to_dict(orient="records")[0]

    def search(self, name: str):
        result = self.df[self.df["Name"].str.contains(name, case=False, na=False)]
        return result.to_dict(orient="records")

    def paginate(self, skip: int, limit: int):
        return self.df.iloc[skip: skip + limit].to_dict(orient="records")