"""
Interactive Network Graph Visualization using Dash and Plotly
Processes JSONL files with entities and relations to create dynamic network graphs.
"""

import os
import json
import pandas as pd
import networkx as nx
from dotenv import load_dotenv
import plotly.graph_objects as go
from dash import Dash, dcc, html, Input, Output, callback
import plotly.express as px

json_file = os.getenv("JSON_FILE")

class NetworkGraphApp:
    """Main application class for network graph visualization."""
    
    def __init__(self, jsonl_file="srs-random-sample-annotated.jsonl"):
        self.jsonl_file = jsonl_file
        self.df = None
        self.app = Dash(__name__)
        self.setup_app()
    
    def load_jsonl(self):
        """Load and parse JSONL file into a pandas DataFrame."""
        data = []
        try:
            with open(self.jsonl_file, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.strip():
                        data.append(json.loads(line))
            self.df = pd.DataFrame(data)
            print(f"Successfully loaded {len(self.df)} records from {self.jsonl_file}")
        except FileNotFoundError:
            print(f"Error: File '{self.jsonl_file}' not found. Creating sample data...")
            self.create_sample_data()
        except Exception as e:
            print(f"Error loading JSONL: {e}")
            self.create_sample_data()
    
    def create_sample_data(self):
        """Create sample data for demonstration purposes."""
        sample_data = [
            {
                "id": 1,
                "text": "Sample text about AI and machine learning",
                "source": "research_paper",
                "project_id": "project_a",
                "type": "document",
                "entities": [
                    {"id": 1, "label": "Technology", "text": "AI", "certainty": 0.95},
                    {"id": 2, "label": "Technology", "text": "Machine Learning", "certainty": 0.92},
                    {"id": 3, "label": "Concept", "text": "Neural Networks", "certainty": 0.88}
                ],
                "relations": [
                    {"id": 1, "from_id": 1, "to_id": 2, "type": "includes"},
                    {"id": 2, "from_id": 2, "to_id": 3, "type": "uses"}
                ]
            },
            {
                "id": 2,
                "text": "Discussion about data science and analytics",
                "source": "blog_post",
                "project_id": "project_a",
                "type": "article",
                "entities": [
                    {"id": 4, "label": "Field", "text": "Data Science", "certainty": 0.97},
                    {"id": 5, "label": "Method", "text": "Analytics", "certainty": 0.90},
                    {"id": 2, "label": "Technology", "text": "Machine Learning", "certainty": 0.85}
                ],
                "relations": [
                    {"id": 3, "from_id": 4, "to_id": 5, "type": "involves"},
                    {"id": 4, "from_id": 4, "to_id": 2, "type": "applies"}
                ]
            },
            {
                "id": 3,
                "text": "Overview of cloud computing services",
                "source": "technical_doc",
                "project_id": "project_b",
                "type": "documentation",
                "entities": [
                    {"id": 6, "label": "Technology", "text": "Cloud Computing", "certainty": 0.96},
                    {"id": 7, "label": "Service", "text": "AWS", "certainty": 0.93},
                    {"id": 8, "label": "Service", "text": "Azure", "certainty": 0.91}
                ],
                "relations": [
                    {"id": 5, "from_id": 6, "to_id": 7, "type": "provides"},
                    {"id": 6, "from_id": 6, "to_id": 8, "type": "provides"}
                ]
            }
        ]
        self.df = pd.DataFrame(sample_data)
        print("Created sample data for demonstration")
    
    def extract_nodes_edges(self, filtered_df):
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
            entities = row.get('entities', [])
            relations = row.get('relations', [])
            
            # Process entities - track by text
            for entity in entities:
                entity_text = entity.get('text', '').strip()
                entity_id = entity.get('id')
                entity_label = entity.get('label', 'Unknown')
                entity_certainty = entity.get('certainty', 0.0)
                
                # Map this ID to its text for later relation processing
                id_to_text_map[entity_id] = entity_text
                
                # If we haven't seen this text before, or if this has higher certainty, update
                if entity_text not in entity_dict:
                    entity_dict[entity_text] = {
                        'text': entity_text,
                        'label': entity_label,
                        'certainty': entity_certainty,
                        'original_ids': [entity_id]
                    }
                else:
                    # Update to higher certainty if available
                    if entity_certainty > entity_dict[entity_text]['certainty']:
                        entity_dict[entity_text]['certainty'] = entity_certainty
                        entity_dict[entity_text]['label'] = entity_label
                    # Track all original IDs for this text
                    if entity_id not in entity_dict[entity_text]['original_ids']:
                        entity_dict[entity_text]['original_ids'].append(entity_id)
            
            # Process relations - convert IDs to text
            for relation in relations:
                from_id = relation.get('from_id')
                to_id = relation.get('to_id')
                
                # Convert IDs to text using our mapping
                from_text = id_to_text_map.get(from_id)
                to_text = id_to_text_map.get(to_id)
                
                # Only add edge if both entities exist
                if from_text and to_text:
                    edge = {
                        'from_text': from_text,
                        'to_text': to_text,
                        'type': relation.get('type', 'related')
                    }
                    # Avoid duplicate edges
                    if edge not in edges_list:
                        edges_list.append(edge)
        
        nodes_list = list(entity_dict.values())
        return nodes_list, edges_list
    
    def get_all_entity_labels(self):
        """Get all unique entity labels from the dataset."""
        all_labels = set()
        for _, row in self.df.iterrows():
            entities = row.get('entities', [])
            for entity in entities:
                all_labels.add(entity.get('label', 'Unknown'))
        return sorted(list(all_labels))
    
    def get_all_relation_types(self):
        """Get all unique relation types from the dataset."""
        all_types = set()
        for _, row in self.df.iterrows():
            relations = row.get('relations', [])
            for relation in relations:
                all_types.add(relation.get('type', 'related'))
        return sorted(list(all_types))
    
    def create_network_graph(self, nodes, edges):
        """Create network graph using NetworkX and Plotly.
        
        Nodes are identified by their text field, not ID.
        """
        if not nodes:
            # Return empty figure if no nodes
            return go.Figure().update_layout(
                title="No data to display",
                plot_bgcolor='white',
                paper_bgcolor='white'
            )
        
        # Create NetworkX graph
        G = nx.DiGraph()
        
        # Add nodes - use text as the node identifier
        for node in nodes:
            node_text = node['text']
            G.add_node(node_text, **node)
        
        # Add edges - use text identifiers
        for edge in edges:
            if edge['from_text'] in G.nodes and edge['to_text'] in G.nodes:
                G.add_edge(edge['from_text'], edge['to_text'], relation_type=edge['type'])
        
        # Calculate layout using spring layout
        if len(G.nodes) > 0:
            pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
        else:
            pos = {}
        
        # Create edge traces with labels
        edge_traces = []
        edge_label_traces = []
        
        for edge in G.edges(data=True):
            x0, y0 = pos[edge[0]]
            x1, y1 = pos[edge[1]]
            
            relation_type = edge[2].get('relation_type', 'related')
            
            # Create edge line
            edge_trace = go.Scatter(
                x=[x0, x1, None],
                y=[y0, y1, None],
                mode='lines',
                line=dict(width=1.5, color='#888'),
                hoverinfo='text',
                hovertext=f"Relation: {relation_type}",
                showlegend=False
            )
            edge_traces.append(edge_trace)
            
            # Add edge label at midpoint
            mid_x = (x0 + x1) / 2
            mid_y = (y0 + y1) / 2
            
            edge_label_trace = go.Scatter(
                x=[mid_x],
                y=[mid_y],
                mode='text',
                text=[relation_type],
                textposition='middle center',
                textfont=dict(size=8, color='#555'),
                hoverinfo='skip',
                showlegend=False
            )
            edge_label_traces.append(edge_label_trace)
            
            # Add arrow annotation
            edge_annotation = dict(
                ax=x0, ay=y0,
                axref='x', ayref='y',
                x=x1, y=y1,
                xref='x', yref='y',
                showarrow=True,
                arrowhead=2,
                arrowsize=1,
                arrowwidth=1.5,
                arrowcolor='#888',
                opacity=0.6
            )
        
        # Prepare node data grouped by label for color coding
        node_data = {'text': [], 'x': [], 'y': [], 'display_text': [], 'label': [], 
                     'certainty': [], 'hover_text': []}
        
        for node_text, node_attrs in G.nodes(data=True):
            x, y = pos[node_text]
            node_data['text'].append(node_text)
            node_data['x'].append(x)
            node_data['y'].append(y)
            node_data['display_text'].append(node_attrs.get('text', ''))
            node_data['label'].append(node_attrs.get('label', 'Unknown'))
            node_data['certainty'].append(node_attrs.get('certainty', 0))
            node_data['hover_text'].append(
                f"<b>{node_attrs.get('text', '')}</b><br>" +
                f"Type: {node_attrs.get('label', 'Unknown')}<br>" +
                f"Certainty: {node_attrs.get('certainty', 0):.2f}"
            )
        
        # Get unique labels for color mapping
        unique_labels = sorted(set(node_data['label']))
        color_palette = px.colors.qualitative.Set2
        color_map = {label: color_palette[i % len(color_palette)] 
                     for i, label in enumerate(unique_labels)}
        
        # Create node traces grouped by label
        node_traces = []
        for label in unique_labels:
            # Filter nodes by label
            label_indices = [i for i, l in enumerate(node_data['label']) if l == label]
            
            if label_indices:
                node_trace = go.Scatter(
                    x=[node_data['x'][i] for i in label_indices],
                    y=[node_data['y'][i] for i in label_indices],
                    mode='markers+text',
                    name=label,
                    marker=dict(
                        size=20,
                        color=color_map[label],
                        line=dict(width=2, color='white')
                    ),
                    text=[node_data['display_text'][i] for i in label_indices],
                    textposition="top center",
                    textfont=dict(size=10),
                    hovertext=[node_data['hover_text'][i] for i in label_indices],
                    hoverinfo='text'
                )
                node_traces.append(node_trace)
        
        # Create figure
        fig = go.Figure(data=edge_traces + edge_label_traces + node_traces)
        
        # Update layout with light theme
        fig.update_layout(
            title={
                'text': "Interactive Network Graph",
                'x': 0.5,
                'xanchor': 'center',
                'font': {'size': 24, 'color': '#333'}
            },
            showlegend=True,
            hovermode='closest',
            plot_bgcolor='white',
            paper_bgcolor='white',
            margin=dict(t=80, b=40, l=40, r=40),
            xaxis=dict(
                showgrid=True,
                gridcolor='#e5e5e5',
                zeroline=False,
                showticklabels=False
            ),
            yaxis=dict(
                showgrid=True,
                gridcolor='#e5e5e5',
                zeroline=False,
                showticklabels=False
            ),
            legend=dict(
                title="Entity Types",
                bgcolor='rgba(255,255,255,0.9)',
                bordercolor='#ccc',
                borderwidth=1
            ),
            height=700
        )
        
        return fig
    
    def setup_app(self):
        """Setup the Dash application layout and callbacks."""
        # Load data
        self.load_jsonl()
        
        # Get unique values for filters
        sources = ['All'] + sorted(self.df['source'].unique().tolist()) if 'source' in self.df.columns else ['All']
        project_ids = ['All'] + sorted(self.df['project_id'].unique().tolist()) if 'project_id' in self.df.columns else ['All']
        entity_labels = self.get_all_entity_labels()
        relation_types = self.get_all_relation_types()
        
        # Define layout
        self.app.layout = html.Div([
            html.Div([
                html.H1(
                    "Network Graph Visualization Dashboard",
                    style={
                        'textAlign': 'center',
                        'color': '#2c3e50',
                        'marginBottom': '30px',
                        'fontFamily': 'Arial, sans-serif'
                    }
                )
            ]),
            
            # First row of filters
            html.Div([
                html.Div([
                    html.Label("Filter by Source:", style={'fontWeight': 'bold', 'marginBottom': '5px'}),
                    dcc.Dropdown(
                        id='source-filter',
                        options=[{'label': src, 'value': src} for src in sources],
                        value='All',
                        clearable=False,
                        style={'width': '100%'}
                    )
                ], style={'width': '45%', 'display': 'inline-block', 'marginRight': '5%'}),
                
                html.Div([
                    html.Label("Filter by Project ID:", style={'fontWeight': 'bold', 'marginBottom': '5px'}),
                    dcc.Dropdown(
                        id='project-filter',
                        options=[{'label': pid, 'value': pid} for pid in project_ids],
                        value='All',
                        clearable=False,
                        style={'width': '100%'}
                    )
                ], style={'width': '45%', 'display': 'inline-block'})
            ], style={'marginBottom': '20px', 'padding': '20px'}),
            
            # Second row of filters
            html.Div([
                html.Div([
                    html.Label("Filter by Entity Label (Multi-select):", style={'fontWeight': 'bold', 'marginBottom': '5px'}),
                    dcc.Dropdown(
                        id='entity-label-filter',
                        options=[{'label': label, 'value': label} for label in entity_labels],
                        value=entity_labels,  # All selected by default
                        multi=True,
                        placeholder="Select entity labels...",
                        style={'width': '100%'}
                    )
                ], style={'width': '45%', 'display': 'inline-block', 'marginRight': '5%'}),
                
                html.Div([
                    html.Label("Filter by Relation Type (Multi-select):", style={'fontWeight': 'bold', 'marginBottom': '5px'}),
                    dcc.Dropdown(
                        id='relation-type-filter',
                        options=[{'label': rel_type, 'value': rel_type} for rel_type in relation_types],
                        value=relation_types,  # All selected by default
                        multi=True,
                        placeholder="Select relation types...",
                        style={'width': '100%'}
                    )
                ], style={'width': '45%', 'display': 'inline-block'})
            ], style={'marginBottom': '30px', 'padding': '0 20px'}),
            
            # Metrics Dashboard
            html.Div([
                html.H2(
                    "📊 Dashboard Metrics",
                    style={
                        'color': '#2c3e50',
                        'marginBottom': '20px',
                        'fontFamily': 'Arial, sans-serif',
                        'fontSize': '24px'
                    }
                ),
                
                # Metric Cards Row
                html.Div([
                    # Total Nodes Card
                    html.Div([
                        html.Div([
                            html.Div([
                                html.I(className="fas fa-circle-nodes", style={'fontSize': '40px', 'color': '#3498db', 'marginBottom': '10px'}),
                            ], style={'textAlign': 'center'}),
                            html.H3("Total Nodes", style={'color': '#7f8c8d', 'fontSize': '16px', 'margin': '10px 0'}),
                            html.H2(id='total-nodes-metric', children="0", style={'color': '#2c3e50', 'fontSize': '36px', 'margin': '0', 'fontWeight': 'bold'}),
                        ], style={
                            'backgroundColor': 'white',
                            'padding': '25px',
                            'borderRadius': '10px',
                            'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
                            'textAlign': 'center',
                            'height': '100%'
                        })
                    ], style={'width': '48%', 'display': 'inline-block', 'marginRight': '4%'}),
                    
                    # Total Relations Card
                    html.Div([
                        html.Div([
                            html.Div([
                                html.I(className="fas fa-project-diagram", style={'fontSize': '40px', 'color': '#e74c3c', 'marginBottom': '10px'}),
                            ], style={'textAlign': 'center'}),
                            html.H3("Total Relations", style={'color': '#7f8c8d', 'fontSize': '16px', 'margin': '10px 0'}),
                            html.H2(id='total-relations-metric', children="0", style={'color': '#2c3e50', 'fontSize': '36px', 'margin': '0', 'fontWeight': 'bold'}),
                        ], style={
                            'backgroundColor': 'white',
                            'padding': '25px',
                            'borderRadius': '10px',
                            'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
                            'textAlign': 'center',
                            'height': '100%'
                        })
                    ], style={'width': '48%', 'display': 'inline-block'}),
                ], style={'marginBottom': '30px'}),
                
                # Charts Row
                html.Div([
                    # Nodes per Label Chart
                    html.Div([
                        dcc.Graph(id='nodes-per-label-chart', config={'displayModeBar': False})
                    ], style={'width': '48%', 'display': 'inline-block', 'marginRight': '4%'}),
                    
                    # Relations per Type Chart
                    html.Div([
                        dcc.Graph(id='relations-per-type-chart', config={'displayModeBar': False})
                    ], style={'width': '48%', 'display': 'inline-block'}),
                ], style={'marginBottom': '30px'}),
                
            ], style={'padding': '20px', 'backgroundColor': '#ecf0f1', 'borderRadius': '10px', 'marginBottom': '30px'}),
            
            # Network Graph
            html.Div([
                html.H2(
                    "🕸️ Network Graph",
                    style={
                        'color': '#2c3e50',
                        'marginBottom': '20px',
                        'fontFamily': 'Arial, sans-serif',
                        'fontSize': '24px'
                    }
                ),
                dcc.Graph(
                    id='network-graph',
                    config={'displayModeBar': True, 'displaylogo': False}
                )
            ], style={'backgroundColor': 'white', 'padding': '20px', 'borderRadius': '10px', 'boxShadow': '0 2px 8px rgba(0,0,0,0.1)'}),
            
            html.Div([
                html.P(
                    f"Data loaded from: {self.jsonl_file} | Total records: {len(self.df)}",
                    style={'textAlign': 'center', 'color': '#7f8c8d', 'marginTop': '20px'}
                )
            ])
        ], style={'padding': '20px', 'fontFamily': 'Arial, sans-serif', 'backgroundColor': '#f8f9fa'})
        
        # Define callbacks
        @self.app.callback(
            [Output('network-graph', 'figure'),
             Output('total-nodes-metric', 'children'),
             Output('total-relations-metric', 'children'),
             Output('nodes-per-label-chart', 'figure'),
             Output('relations-per-type-chart', 'figure')],
            [Input('source-filter', 'value'),
             Input('project-filter', 'value'),
             Input('entity-label-filter', 'value'),
             Input('relation-type-filter', 'value')]
        )
        def update_all_components(source_filter, project_filter, entity_label_filter, relation_type_filter):
            """Update all dashboard components based on filter selections."""
            filtered_df = self.df.copy()
            
            # Apply source filter
            if source_filter != 'All':
                filtered_df = filtered_df[filtered_df['source'] == source_filter]
            
            # Apply project_id filter
            if project_filter != 'All':
                filtered_df = filtered_df[filtered_df['project_id'] == project_filter]
            
            # Extract nodes and edges
            nodes, edges = self.extract_nodes_edges(filtered_df)
            
            # Apply entity label filter
            if entity_label_filter:
                nodes = [node for node in nodes if node['label'] in entity_label_filter]
                # Get text values of filtered nodes
                valid_node_texts = {node['text'] for node in nodes}
                # Filter edges to only include those connecting valid nodes
                edges = [edge for edge in edges 
                        if edge['from_text'] in valid_node_texts and edge['to_text'] in valid_node_texts]
            
            # Apply relation type filter
            if relation_type_filter:
                edges = [edge for edge in edges if edge['type'] in relation_type_filter]
                # Get text values of nodes that are part of the filtered edges
                connected_node_texts = set()
                for edge in edges:
                    connected_node_texts.add(edge['from_text'])
                    connected_node_texts.add(edge['to_text'])
                # Keep only nodes that are connected by filtered edges
                nodes = [node for node in nodes if node['text'] in connected_node_texts]
            
            # Create network graph
            network_fig = self.create_network_graph(nodes, edges)
            
            # Calculate metrics
            total_nodes = len(nodes)
            total_relations = len(edges)
            
            # Create nodes per label chart
            if nodes:
                label_counts = {}
                for node in nodes:
                    label = node['label']
                    label_counts[label] = label_counts.get(label, 0) + 1
                
                # Sort by count descending
                sorted_labels = sorted(label_counts.items(), key=lambda x: x[1], reverse=True)
                labels = [item[0] for item in sorted_labels]
                counts = [item[1] for item in sorted_labels]
                
                # Get colors matching the network graph
                unique_labels = sorted(set([node['label'] for node in nodes]))
                color_palette = px.colors.qualitative.Set2
                color_map = {label: color_palette[i % len(color_palette)] 
                           for i, label in enumerate(unique_labels)}
                colors = [color_map[label] for label in labels]
                
                nodes_chart = go.Figure(data=[
                    go.Bar(
                        x=labels,
                        y=counts,
                        marker=dict(color=colors),
                        text=counts,
                        textposition='auto',
                        hovertemplate='<b>%{x}</b><br>Count: %{y}<extra></extra>'
                    )
                ])
                nodes_chart.update_layout(
                    title={
                        'text': 'Nodes per Entity Label',
                        'x': 0.5,
                        'xanchor': 'center',
                        'font': {'size': 18, 'color': '#2c3e50'}
                    },
                    xaxis_title='Entity Label',
                    yaxis_title='Count',
                    plot_bgcolor='white',
                    paper_bgcolor='white',
                    height=300,
                    margin=dict(t=60, b=60, l=60, r=20),
                    xaxis=dict(showgrid=False, tickangle=-45),
                    yaxis=dict(showgrid=True, gridcolor='#e5e5e5')
                )
            else:
                nodes_chart = go.Figure()
                nodes_chart.update_layout(
                    title='Nodes per Entity Label',
                    plot_bgcolor='white',
                    paper_bgcolor='white',
                    height=300,
                    annotations=[dict(
                        text='No data available',
                        xref='paper',
                        yref='paper',
                        x=0.5,
                        y=0.5,
                        showarrow=False,
                        font=dict(size=16, color='#7f8c8d')
                    )]
                )
            
            # Create relations per type chart
            if edges:
                type_counts = {}
                for edge in edges:
                    edge_type = edge['type']
                    type_counts[edge_type] = type_counts.get(edge_type, 0) + 1
                
                # Sort by count descending
                sorted_types = sorted(type_counts.items(), key=lambda x: x[1], reverse=True)
                types = [item[0] for item in sorted_types]
                counts = [item[1] for item in sorted_types]
                
                relations_chart = go.Figure(data=[
                    go.Bar(
                        x=types,
                        y=counts,
                        marker=dict(color='#e74c3c'),
                        text=counts,
                        textposition='auto',
                        hovertemplate='<b>%{x}</b><br>Count: %{y}<extra></extra>'
                    )
                ])
                relations_chart.update_layout(
                    title={
                        'text': 'Relations per Type',
                        'x': 0.5,
                        'xanchor': 'center',
                        'font': {'size': 18, 'color': '#2c3e50'}
                    },
                    xaxis_title='Relation Type',
                    yaxis_title='Count',
                    plot_bgcolor='white',
                    paper_bgcolor='white',
                    height=300,
                    margin=dict(t=60, b=60, l=60, r=20),
                    xaxis=dict(showgrid=False, tickangle=-45),
                    yaxis=dict(showgrid=True, gridcolor='#e5e5e5')
                )
            else:
                relations_chart = go.Figure()
                relations_chart.update_layout(
                    title='Relations per Type',
                    plot_bgcolor='white',
                    paper_bgcolor='white',
                    height=300,
                    annotations=[dict(
                        text='No data available',
                        xref='paper',
                        yref='paper',
                        x=0.5,
                        y=0.5,
                        showarrow=False,
                        font=dict(size=16, color='#7f8c8d')
                    )]
                )
            
            return network_fig, str(total_nodes), str(total_relations), nodes_chart, relations_chart
    
    def run(self, debug=True, port=8050):
        """Run the Dash application."""
        print(f"\n{'='*60}")
        print(f"Starting Network Graph Visualization Dashboard")
        print(f"{'='*60}")
        print(f"Access the dashboard at: http://127.0.0.1:{port}")
        print(f"Press Ctrl+C to stop the server")
        print(f"{'='*60}\n")
        
        self.app.run(debug=debug, port=port, host='0.0.0.0')


if __name__ == '__main__':
    # Create and run the application
    app = NetworkGraphApp(jsonl_file=json_file)
    app.run(debug=True, port=8060)