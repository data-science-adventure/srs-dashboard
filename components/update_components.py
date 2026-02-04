import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from components.extraction_helper import extract_nodes_edges, count_sentences_by_source
from components.network_graph import create_network_graph

def update_components(
    source_filter,
    project_filter,
    entity_label_filter,
    relation_type_filter,
    filtered_df,
):
    """
    Orchestrates the data filtering and visualization logic for the dashboard.

    This function processes the raw requirements data through a multi-stage
    filtering pipeline (source, project, entity labels, and relations) to
    generate the network graph and associated statistical bar charts.

    Args:
        source_filter (str): The selected source system (e.g., 'System A' or 'All').
        project_filter (str): The selected project identifier.
        entity_label_filter (list): List of entity categories to include.
        relation_type_filter (list): List of relationship types to include.
        filtered_df (pd.DataFrame): The base requirement engineering dataset.

    Returns:
        tuple: (
            network_fig (go.Figure),      # Interactive Plotly Network Graph
            total_rows (str),             # Count of requirements after filtering
            total_nodes (str),            # Count of unique entities
            total_relations (str),        # Count of unique relationships
            sentences_per_source_chart    # Count of number of sentences per source
            count_sentences_by_source_and_type_chart    # Count of number of sentences per source and type
            nodes_chart (go.Figure),      # Bar chart: Entity Label distribution
            relations_chart (go.Figure)   # Bar chart: Relation Type distribution
        )
    """

    # --- STAGE 1: GLOBAL DATASET FILTERING ---
    if source_filter != "All":
        filtered_df = filtered_df[filtered_df["source"] == source_filter]

    if project_filter != "All":
        filtered_df = filtered_df[filtered_df["project_id"] == project_filter]

    # Transform tabular data into Graph components (Nodes/Edges)
    nodes, edges = extract_nodes_edges(filtered_df)

    # --- STAGE 2: ENTITY & SPAN FILTERING ---
    if entity_label_filter:
        nodes = [node for node in nodes if node["label"] in entity_label_filter]

        # Cascading Filter: Only keep edges where both nodes survived the label filter
        valid_node_texts = {node["text"] for node in nodes}
        edges = [
            edge
            for edge in edges
            if edge["from_text"] in valid_node_texts
            and edge["to_text"] in valid_node_texts
        ]

    # --- STAGE 3: RELATIONSHIP FILTERING ---
    if relation_type_filter:
        edges = [edge for edge in edges if edge["type"] in relation_type_filter]

        # Cleanup: Remove "orphan" nodes that no longer have active relations
        connected_node_texts = set()
        for edge in edges:
            connected_node_texts.add(edge["from_text"])
            connected_node_texts.add(edge["to_text"])
        nodes = [node for node in nodes if node["text"] in connected_node_texts]

    # Generate the main visualization graph
    network_fig = create_network_graph(nodes, edges)

    # Calculate numeric KPIs
    total_nodes = len(nodes)
    total_relations = len(edges)

    # --- STAGE 3.1: SENTENCES COUNT BY SOURCE CHART GENERATION ---
    source_count = count_sentences_by_source(filtered_df)
    count_sentences_by_source_chart = create_sentence_by_source_chart(source_count)
    cross_tab = pd.crosstab(filtered_df['source'], filtered_df['type_grouped'])
    count_sentences_by_source_and_type_chart = create_grouped_bar(cross_tab)


    # --- STAGE 4: STATISTICAL CHART GENERATION (Nodes) ---
    if nodes:
        # Aggregating node counts per label
        label_counts = {}
        for node in nodes:
            label = node["label"]
            label_counts[label] = label_counts.get(label, 0) + 1

        sorted_labels = sorted(label_counts.items(), key=lambda x: x[1], reverse=True)
        labels = [item[0] for item in sorted_labels]
        counts = [item[1] for item in sorted_labels]

        # Sync chart colors with the network graph palette
        unique_labels = sorted(set([node["label"] for node in nodes]))
        color_palette = px.colors.qualitative.Set2
        color_map = {
            label: color_palette[i % len(color_palette)]
            for i, label in enumerate(unique_labels)
        }
        colors = [color_map[label] for label in labels]

        nodes_chart = go.Figure(
            data=[
                go.Bar(
                    x=labels,
                    y=counts,
                    marker=dict(color=colors),
                    text=counts,
                    textposition="auto",
                    hovertemplate="<b>%{x}</b><br>Count: %{y}<extra></extra>",
                )
            ]
        )
        nodes_chart.update_layout(
            title={
                "text": "Nodes per Entity Label",
                "x": 0.5,
                "xanchor": "center",
                "font": {"size": 18, "color": "#2c3e50"},
            },
            xaxis_title="Entity Label",
            yaxis_title="Count",
            plot_bgcolor="white",
            paper_bgcolor="white",
            height=300,
            margin=dict(t=60, b=60, l=60, r=20),
            xaxis=dict(showgrid=False, tickangle=-45),
            yaxis=dict(showgrid=True, gridcolor="#e5e5e5"),
        )
    else:
        # Empty state fallback
        nodes_chart = _create_empty_fig("Nodes per Entity Label")

    # --- STAGE 5: STATISTICAL CHART GENERATION (Relations) ---
    if edges:
        type_counts = {}
        for edge in edges:
            edge_type = edge["type"]
            type_counts[edge_type] = type_counts.get(edge_type, 0) + 1

        sorted_types = sorted(type_counts.items(), key=lambda x: x[1], reverse=True)
        types = [item[0] for item in sorted_types]
        counts = [item[1] for item in sorted_types]

        relations_chart = go.Figure(
            data=[
                go.Bar(
                    x=types,
                    y=counts,
                    marker=dict(color="#e74c3c"),  # Uniform color for relations
                    text=counts,
                    textposition="auto",
                    hovertemplate="<b>%{x}</b><br>Count: %{y}<extra></extra>",
                )
            ]
        )
        relations_chart.update_layout(
            title={
                "text": "Relations per Type",
                "x": 0.5,
                "xanchor": "center",
                "font": {"size": 18, "color": "#2c3e50"},
            },
            xaxis_title="Relation Type",
            yaxis_title="Count",
            plot_bgcolor="white",
            paper_bgcolor="white",
            height=300,
            margin=dict(t=60, b=60, l=60, r=20),
            xaxis=dict(showgrid=False, tickangle=-45),
            yaxis=dict(showgrid=True, gridcolor="#e5e5e5"),
        )
    else:
        relations_chart = _create_empty_fig("Relations per Type")

    return (
        network_fig,
        str(len(filtered_df)),
        str(total_nodes),
        str(total_relations),
        count_sentences_by_source_chart,
        count_sentences_by_source_and_type_chart,
        nodes_chart,
        relations_chart,
    )


def _create_empty_fig(title):
    """Internal helper to create consistent 'No Data' visuals."""
    fig = go.Figure()
    fig.update_layout(
        title=title,
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=300,
        annotations=[
            dict(
                text="No data available",
                xref="paper",
                yref="paper",
                x=0.5,
                y=0.5,
                showarrow=False,
                font=dict(size=16, color="#7f8c8d"),
            )
        ],
    )
    return fig


def create_sentence_by_source_chart(source_count):
    # --- STAGE 3.1: SENTENCES COUNT BY SOURCE CHART GENERATION ---
    if source_count:
        sorted_source = sorted(source_count.items(), key=lambda x: x[1], reverse=True)
        sources = [item[0] for item in sorted_source]
        counts = [item[1] for item in sorted_source]

        count_sentences_by_source_chart = go.Figure(
            data=[
                go.Bar(
                    x=sources,
                    y=counts,
                    marker=dict(color="#e74c3c"),  # Uniform color for relations
                    text=counts,
                    textposition="auto",
                    hovertemplate="<b>%{x}</b><br>Count: %{y}<extra></extra>",
                )
            ]
        )
        count_sentences_by_source_chart.update_layout(
            title={
                "text": "Sentences per source",
                "x": 0.5,
                "xanchor": "center",
                "font": {"size": 18, "color": "#2c3e50"},
            },
            xaxis_title="Source",
            yaxis_title="Count",
            plot_bgcolor="white",
            paper_bgcolor="white",
            height=300,
            margin=dict(t=60, b=60, l=60, r=20),
            xaxis=dict(showgrid=False, tickangle=-45),
            yaxis=dict(showgrid=True, gridcolor="#e5e5e5"),
        )
    else:
        count_sentences_by_source_chart = _create_empty_fig("Sentences per source")

    return count_sentences_by_source_chart



def create_grouped_bar(cross_tab):
    # 1. Calculate the total for each source and sort descending
    # This creates a Series where index = source and value = sum(Functional + Non-Functional)
    totals = cross_tab.sum(axis=1).sort_values(ascending=False)
    
    # 2. Reorder the cross_tab based on this sorted index
    sorted_cross_tab = cross_tab.loc[totals.index]
    
    # Prepare the x-axis from the sorted index
    sources = sorted_cross_tab.index.tolist()
    
    color_map = {
        "Functional": "#3498db",
        "Non-Functional": "#e74c3c"
    }
    
    figures = []
    
    # 3. Create the traces using the sorted data
    for category in sorted_cross_tab.columns:
        counts = sorted_cross_tab[category].tolist()
        
        figures.append(
            go.Bar(
                name=category,
                x=sources,
                y=counts,
                text=counts,
                textposition='auto',
                marker_color=color_map.get(category, "#7f8c8d"),
                hovertemplate="<b>%{x}</b><br>" + category + ": %{y}<extra></extra>"
            )
        )

    fig = go.Figure(data=figures)

    # 4. Final Layout Adjustments
    fig.update_layout(
        barmode='group',
        title={
            'text': "Sources Ranked by Total Requirements (Descending)",
            'x': 0.5,
            'xanchor': 'center'
        },
        xaxis_title="Source System",
        yaxis_title="Count",
        legend_title="Type",
        template="plotly_white",
        margin=dict(t=80)
    )
    
    return fig