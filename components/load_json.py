import json
import pandas as pd
from typing import Optional

def load_jsonl(jsonl_file: str) -> Optional[pd.DataFrame]:
    """
    Loads and parses a JSON Lines (.jsonl) file into a pandas DataFrame.

    This function reads a file line-by-line, converts each line into a 
    dictionary, and aggregates them into a DataFrame. It is memory-efficient 
    for large datasets compared to loading a single massive JSON object.

    Args:
        jsonl_file (str): The system path to the .jsonl file.

    Returns:
        pd.DataFrame: A DataFrame containing the parsed data.
        None: Returns None if a FileNotFoundError or parsing error occurs.

    Raises:
        json.JSONDecodeError: If a line in the file is not valid JSON.
    """
    data = []
    try:
        # Open with utf-8 to ensure special characters in text are preserved
        with open(jsonl_file, "r", encoding="utf-8") as f:
            for line in f:
                # Strip whitespace to avoid empty line errors
                clean_line = line.strip()
                if clean_line:
                    data.append(json.loads(clean_line))
        
        print(f"✅ Successfully loaded {len(data)} records from {jsonl_file}")
        df = pd.DataFrame(data)
        label_mapping = {
            "F": "Functional",
            "Functional": "Functional",
            "Functionality": "Functional",
        }

        # Apply mapping to the pandas DataFrame
        df["type_grouped"] = df["type"].apply(lambda x: label_mapping.get(x, "Non-Functional"))
        return df

    except FileNotFoundError:
        print(f"❌ Error: File '{jsonl_file}' not found.")
        return None
        
    except Exception as e:
        print(f"❌ Unexpected error loading JSONL: {e}")
        return None