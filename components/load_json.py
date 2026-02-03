import os
import json
import pandas as pd
import networkx as nx
from dotenv import load_dotenv
import plotly.graph_objects as go
from dash import Dash, dcc, html, Input, Output, callback
import plotly.express as px


def load_jsonl(jsonl_file):
    """Load and parse JSONL file into a pandas DataFrame."""
    data = []
    try:
        with open(jsonl_file, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    data.append(json.loads(line))
        print(f"Successfully loaded {len(data)} records from {jsonl_file}")
        return pd.DataFrame(data)
    except FileNotFoundError:
        print(f"Error: File '{jsonl_file}' not found. Creating sample data...")
    except Exception as e:
        print(f"Error loading JSONL: {e}")
