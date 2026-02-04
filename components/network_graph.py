import networkx as nx
import plotly.graph_objects as go
import plotly.express as px

def create_network_graph(nodes, edges):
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