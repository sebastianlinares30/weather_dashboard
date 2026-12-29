import pandas as pd
import io

class AsyncCSVLoader:
    async def load_uploaded_csv(self, uploaded_file):
        file_contents = uploaded_file.read().decode('utf-8')
        dataframe = pd.read_csv(io.StringIO(file_contents))

        print("Total Records Loaded:", len(dataframe))

        return dataframe
