from utils.data_handler import DataHandler

file_path = 'data/AirQualityUCI.csv'

data_handler = DataHandler(file_path)

data_handler.load_data()
data_handler.preprocess_data()

print(data_handler.data.head())
