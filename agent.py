import matplotlib.pyplot as plt
import pandas as pd

def run_agent(query, df):
    try:
        # 🧠 Prompt to simulate AI thinking (we'll connect real LLM later)
        prompt = f"""
        You are a Python data analyst.

        Data columns: {list(df.columns)}

        Sample data:
        {df.head().to_string()}

        User question: {query}

        Write Python code using pandas and matplotlib.
        Store final result in variable 'result'.
        Save plots as 'plot.png' if needed.
        """

        # 🔥 Simple AI simulation (we'll replace with real AI soon)

        if "summary" in query:
            result = df.describe().to_string()
            return {"text": result}

        elif "correlation" in query:
            result = df.corr().to_string()
            return {"text": result}

        elif "plot" in query or "graph" in query:
            num_cols = df.select_dtypes(include=['number']).columns

            if len(num_cols) == 0:
                return {"text": "No numeric columns available for plotting"}

            col = num_cols[0]

            df[col].plot()
            plt.title(f"{col} distribution")

            path = "plot.png"
            plt.savefig(path)
            plt.clf()

            return {"text": f"Plot of {col}", "plot": path}

        else:
            return {"text": "Try asking for summary, correlation, or graph"}

    except Exception as e:
        return {"text": f"Error: {str(e)}"}