"""
Interactive Network Graph Visualization using Dash and Plotly
Processes JSONL files with entities and relations to create dynamic network graphs.
"""

import os
from dotenv import load_dotenv
from dash import Dash, Input, Output, callback
from components.load_json import load_jsonl
from components.extraction_helper import (
    extract_nodes_edges,
    get_all_entity_labels,
    get_all_relation_types,
)
from components.network_graph import create_network_graph
from components.layout import create_layout
from components.update_components import update_components

# Load environment variables for configuration (e.g., file paths)
load_dotenv()
JSON_FILE_ENV = os.getenv("JSON_FILE")
DEBUG = os.getenv("DEBUG", "FALSE").lower() == "true"

class NetworkGraphApp:
    """
    Main application class that encapsulates the Network Graph Visualization Dashboard.

    This class handles data ingestion, initializes the Dash framework, manages 
    the component lifecycle, and serves as the primary controller for 
    interactive callbacks.
    """

    def __init__(self, jsonl_file="srs-random-sample-annotated.jsonl"):
        """
        Initializes the application instance.

        Args:
            jsonl_file (str): Path to the annotated JSONL file containing entities/relations.
        """
        self.jsonl_file = jsonl_file
        self.df = None
        self.app = Dash(__name__)
        self.setup_app()

    def extract_nodes_edges(self, filtered_df):
        """Wrapper to extract graph primitives from the raw DataFrame."""
        return extract_nodes_edges(filtered_df)

    def get_all_entity_labels(self):
        """
        Retrieves a unique list of all entity labels (e.g., PERSON, ORG) 
        present in the loaded dataset.
        """
        return get_all_entity_labels(self.df)

    def get_all_relation_types(self):
        """
        Retrieves a unique list of all relation types (e.g., WORKS_AT, INCLUDES) 
        present in the dataset.
        """
        return get_all_relation_types(self.df)

    def create_network_graph(self, nodes, edges):
        """
        Generates a Plotly-based Network Graph.

        Note: Nodes are mapped by their semantic 'text' field to ensure 
        visual consistency across different source segments.
        """
        return create_network_graph(nodes, edges)

    def setup_app(self):
        """
        Configures the Dash application by loading data, generating the UI layout, 
        and registering state-aware callbacks.
        """
        # 1. Initialize Data State
        self.df = load_jsonl(self.jsonl_file)

        # 2. Extract Dynamic Filter Options
        sources = (
            ["All"] + sorted(self.df["source"].unique().tolist())
            if "source" in self.df.columns
            else ["All"]
        )
        project_ids = (
            ["All"] + sorted(self.df["project_id"].unique().tolist())
            if "project_id" in self.df.columns
            else ["All"]
        )
        entity_labels = self.get_all_entity_labels()
        relation_types = self.get_all_relation_types()

        # 3. Mount UI Layout
        self.app.layout = create_layout(
            sources,
            project_ids,
            entity_labels,
            relation_types,
            self.jsonl_file,
            self.df,
        )

        # 4. Define Interactivity (Reactive Callbacks)
        @self.app.callback(
            [
                Output("network-graph", "figure"),
                Output("total-rows-metric", "children"),
                Output("total-nodes-metric", "children"),
                Output("total-relations-metric", "children"),
                Output("sentences-per-source-chart", "figure"),
                Output("sentences-per-source-and-type-chart", "figure"),
                Output("nodes-per-label-chart", "figure"),
                Output("relations-per-type-chart", "figure"),
            ],
            [
                Input("source-filter", "value"),
                Input("project-filter", "value"),
                Input("entity-label-filter", "value"),
                Input("relation-type-filter", "value"),
            ],
        )
        def update_components_callback(
            source_filter, project_filter, entity_label_filter, relation_type_filter
        ):
            """
            Internal reactive callback that triggers whenever a filter is changed.
            It passes the current state to the update_components orchestration logic.
            """
            filtered_df = self.df.copy()  # Ensure immutability of the base dataset

            return update_components(
                source_filter,
                project_filter,
                entity_label_filter,
                relation_type_filter,
                filtered_df,
            )

    def run(self, debug=True, port=8050):
        """
        Launches the local development server.

        Args:
            debug (bool): Enables hot-reloading and detailed error messaging.
            port (int): The local port to bind the server to.
        """
        print(f"\n{'='*60}")
        print(f"Starting Network Graph Visualization Dashboard")
        print(f"{'='*60}")
        print(f"Access the dashboard at: http://127.0.0.1:{port}")
        print(f"Press Ctrl+C to stop the server")
        print(f"{'='*60}\n")

        # Run on 0.0.0.0 to allow access from local network or containers
        self.app.run(debug=debug, port=port, host="0.0.0.0")


if __name__ == "__main__":
    # Application Entry Point
    # Uses environment variable for the input file, with a local fallback
    app = NetworkGraphApp(jsonl_file=JSON_FILE_ENV)
    app.run(debug=DEBUG, port=8060)