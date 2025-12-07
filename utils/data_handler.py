import pandas as pd

class DataHandler:
    def __init__(self, file_path):
        self.file_path = file_path
        self.data = None

    def load_data(self):
        """Load data from a CSV file."""
        try:
            self.data = pd.read_csv(self.file_path)
            print("Data loaded successfully!")
        except FileNotFoundError:
            print(f"Error: File {self.file_path} not found.")
        except Exception as e:
            print(f"Error: {e}")
    
    def preprocess_data(self):

        """Preprocess data (e.g., handling missing values)."""
        
        if self.data is not None:
            numeric_columns = self.data.select_dtypes(include=['number'])

            
            self.data[numeric_columns.columns] = numeric_columns.fillna(numeric_columns.mean())
            
            print("Data preprocessed.")
        else:
            print("Error: No data to preprocess.")

