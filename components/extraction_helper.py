import os
import json
import pandas as pd
import networkx as nx
from dotenv import load_dotenv
import plotly.graph_objects as go
from dash import Dash, dcc, html, Input, Output, callback
import plotly.express as px
from components.load_json import load_jsonl


def extract_nodes_edges(filtered_df):
    """Extract nodes and edges from filtered DataFrame.

    Entities are uniqued by their text value, not by ID.
    This means 'Machine Learning' with id=4 and id=10 are treated as the same entity.
    """
    nodes_list = []
    edges_list = []

    # Track unique entities by text (not ID)
    entity_dict = {}  # Key: text, Value: entity data
    # Map original IDs to text for relation processing
    id_to_text_map = {}

    for _, row in filtered_df.iterrows():
        entities = row.get("entities", [])
        relations = row.get("relations", [])

        # Process entities - track by text
        for entity in entities:
            entity_text = entity.get("text", "").strip()
            entity_id = entity.get("id")
            entity_label = entity.get("label", "Unknown")
            entity_certainty = entity.get("certainty", 0.0)

            # Map this ID to its text for later relation processing
            id_to_text_map[entity_id] = entity_text

            # If we haven't seen this text before, or if this has higher certainty, update
            if entity_text not in entity_dict:
                entity_dict[entity_text] = {
                    "text": entity_text,
                    "label": entity_label,
                    "certainty": entity_certainty,
                    "original_ids": [entity_id],
                }
            else:
                # Update to higher certainty if available
                if entity_certainty > entity_dict[entity_text]["certainty"]:
                    entity_dict[entity_text]["certainty"] = entity_certainty
                    entity_dict[entity_text]["label"] = entity_label
                # Track all original IDs for this text
                if entity_id not in entity_dict[entity_text]["original_ids"]:
                    entity_dict[entity_text]["original_ids"].append(entity_id)

        # Process relations - convert IDs to text
        for relation in relations:
            from_id = relation.get("from_id")
            to_id = relation.get("to_id")

            # Convert IDs to text using our mapping
            from_text = id_to_text_map.get(from_id)
            to_text = id_to_text_map.get(to_id)

            # Only add edge if both entities exist
            if from_text and to_text:
                edge = {
                    "from_text": from_text,
                    "to_text": to_text,
                    "type": relation.get("type", "related"),
                }
                # Avoid duplicate edges
                if edge not in edges_list:
                    edges_list.append(edge)

    nodes_list = list(entity_dict.values())
    return nodes_list, edges_list


def count_sentences_by_source(filtered_df):

    source_counts = {}
    for _, row in filtered_df.iterrows():
        source = row.get("source", "None")
        source_counts[source] = source_counts.get(source, 0) + 1
    return source_counts


def get_all_entity_labels(df):
    """Get all unique entity labels from the dataset."""
    all_labels = set()
    for _, row in df.iterrows():
        entities = row.get("entities", [])
        for entity in entities:
            all_labels.add(entity.get("label", "Unknown"))
    return sorted(list(all_labels))


def get_all_relation_types(df):
    """Get all unique relation types from the dataset."""
    all_types = set()
    for _, row in df.iterrows():
        relations = row.get("relations", [])
        for relation in relations:
            all_types.add(relation.get("type", "related"))
    return sorted(list(all_types))
