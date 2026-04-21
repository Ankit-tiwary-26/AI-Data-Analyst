import pandas as pd

def load_file(file):
    try:
        # Try multiple formats
        try:
            df = pd.read_csv(file)
        except:
            file.seek(0)
            df = pd.read_csv(file, encoding='latin1')

        # 🔥 CLEAN DATA
        df = df.drop_duplicates()
        df = df.dropna(how='all')

        # Convert numeric columns
        for col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='ignore')

        return df

    except Exception as e:
        return str(e)