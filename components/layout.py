from dash import dcc, html

def create_layout(sources, project_ids, entity_labels, relation_types, jsonl_file, df):
    """
    Constructs the UI layout for the Network Graph Visualization Dashboard.

    This function uses Plotly Dash components to build a responsive, single-page 
    interface divided into four main sections: a header, a filter panel, a 
    metrics dashboard with KPI cards, and the interactive network visualization.

    Args:
        sources (list): List of unique data sources for the source dropdown.
        project_ids (list): List of unique project IDs for the project dropdown.
        entity_labels (list): List of valid entity types (e.g., ACTOR, CLASS).
        relation_types (list): List of relationship types (e.g., USES, EXTENDS).
        jsonl_file (str): The filename of the source dataset for the footer display.
        df (pd.DataFrame): The loaded dataset used to calculate global record counts.

    Returns:
        html.Div: A top-level Dash HTML component containing the entire UI tree.
    """
    return html.Div(
        [
            # --- HEADER SECTION ---
            html.Div(
                [
                    html.H1(
                        "Network Graph Visualization Dashboard",
                        style={
                            "textAlign": "center",
                            "color": "#2c3e50",
                            "marginBottom": "30px",
                            "fontFamily": "Arial, sans-serif",
                        },
                    )
                ]
            ),

            # --- FILTER PANEL: ROW 1 (Source & Project) ---
            html.Div(
                [
                    html.Div(
                        [
                            html.Label("Filter by Source:", style={"fontWeight": "bold", "marginBottom": "5px"}),
                            dcc.Dropdown(
                                id="source-filter",
                                options=[{"label": src, "value": src} for src in sources],
                                value="All",
                                clearable=False,
                                style={"width": "100%"},
                            ),
                        ],
                        style={"width": "45%", "display": "inline-block", "marginRight": "5%"},
                    ),
                    html.Div(
                        [
                            html.Label("Filter by Project ID:", style={"fontWeight": "bold", "marginBottom": "5px"}),
                            dcc.Dropdown(
                                id="project-filter",
                                options=[{"label": pid, "value": pid} for pid in project_ids],
                                value="All",
                                clearable=False,
                                style={"width": "100%"},
                            ),
                        ],
                        style={"width": "45%", "display": "inline-block"},
                    ),
                ],
                style={"marginBottom": "0px", "padding": "20px"},
            ),

            # --- FILTER PANEL: ROW 2 (Multi-select Labels & Relations) ---
            html.Div(
                [
                    html.Div(
                        [
                            html.Label("Filter by Entity Label (Multi-select):", style={"fontWeight": "bold", "marginBottom": "5px"}),
                            dcc.Dropdown(
                                id="entity-label-filter",
                                options=[{"label": label, "value": label} for label in entity_labels],
                                value=entity_labels,  # Select all by default
                                multi=True,
                                placeholder="Select entity labels...",
                                style={"width": "100%"},
                            ),
                        ],
                        style={"width": "45%", "display": "inline-block", "marginRight": "5%"},
                    ),
                    html.Div(
                        [
                            html.Label("Filter by Relation Type (Multi-select):", style={"fontWeight": "bold", "marginBottom": "5px"}),
                            dcc.Dropdown(
                                id="relation-type-filter",
                                options=[{"label": rel_type, "value": rel_type} for rel_type in relation_types],
                                value=relation_types,  # Select all by default
                                multi=True,
                                placeholder="Select relation types...",
                                style={"width": "100%"},
                            ),
                        ],
                        style={"width": "45%", "display": "inline-block"},
                    ),
                ],
                style={"marginBottom": "30px", "padding": "0 20px"},
            ),

            # --- METRICS & CHARTS DASHBOARD ---
            html.Div(
                [
                    html.H2("📊 Dashboard Metrics", style={"color": "#2c3e50", "marginBottom": "20px", "fontFamily": "Arial, sans-serif", "fontSize": "24px"}),
                    
                    # KPI Card Container
                    html.Div(
                        [
                            # Total Rows KPI
                            _create_metric_card("Total Rows", "total-rows-metric", "fa-circle-nodes", "#3498db"),
                            # Total Nodes KPI
                            _create_metric_card("Total Nodes", "total-nodes-metric", "fa-circle-nodes", "#3498db", margin="4%"),
                            # Total Relations KPI
                            _create_metric_card("Total Relations", "total-relations-metric", "fa-project-diagram", "#e74c3c", is_last=True),
                        ],
                        style={"marginBottom": "30px"},
                    ),

                    # Statistical Charts Row
                    html.Div(
                        [
                            html.Div([dcc.Graph(id="sentences-per-source-chart", config={"displayModeBar": False})],
                                     style={"width": "48%", "display": "inline-block", "marginRight": "4%", "marginBottom": "30px"}),

                            html.Div([dcc.Graph(id="sentences-per-source-and-type-chart", config={"displayModeBar": False})],
                                     style={"width": "48%", "display": "inline-block", "marginBottom": "30px"}),

                            html.Div([dcc.Graph(id="nodes-per-label-chart", config={"displayModeBar": False})],
                                     style={"width": "48%", "display": "inline-block", "marginRight": "4%"}),
                            html.Div([dcc.Graph(id="relations-per-type-chart", config={"displayModeBar": False})],
                                     style={"width": "48%", "display": "inline-block"}),
                        ],
                        style={"marginBottom": "30px"},
                    ),
                ],
                style={"padding": "20px", "backgroundColor": "#ecf0f1", "borderRadius": "10px", "marginBottom": "30px"},
            ),

            # --- MAIN VISUALIZATION: NETWORK GRAPH ---
            html.Div(
                [
                    html.H2("🕸️ Network Graph", style={"color": "#2c3e50", "marginBottom": "20px", "fontFamily": "Arial, sans-serif", "fontSize": "24px"}),
                    dcc.Graph(id="network-graph", config={"displayModeBar": True, "displaylogo": False}),
                ],
                style={"backgroundColor": "white", "padding": "20px", "borderRadius": "10px", "boxShadow": "0 2px 8px rgba(0,0,0,0.1)"},
            ),

            # --- FOOTER ---
            html.Div(
                [
                    html.P(f"Data loaded from: {jsonl_file} | Total records: {len(df)}",
                           style={"textAlign": "center", "color": "#7f8c8d", "marginTop": "20px"})
                ]
            ),
        ],
        style={"padding": "20px", "fontFamily": "Arial, sans-serif", "backgroundColor": "#f8f9fa"},
    )

def _create_metric_card(title, component_id, icon_class, icon_color, margin="4%", is_last=False):
    """
    Helper function to generate a standardized KPI metric card.
    Note: Refactored logic to keep the main layout clean.
    """
    width = "30%"
    display_style = {"width": width, "display": "inline-block"}
    if not is_last:
        display_style["marginRight"] = margin

    return html.Div(
        [
            html.Div(
                [
                    html.Div([html.I(className=f"fas {icon_class}", style={"fontSize": "40px", "color": icon_color, "marginBottom": "10px"})],
                             style={"textAlign": "center"}),
                    html.H3(title, style={"color": "#7f8c8d", "fontSize": "16px", "margin": "10px 0"}),
                    html.H2(id=component_id, children="0", style={"color": "#2c3e50", "fontSize": "36px", "margin": "0", "fontWeight": "bold"}),
                ],
                style={
                    "backgroundColor": "white", "padding": "25px", "borderRadius": "10px",
                    "boxShadow": "0 2px 8px rgba(0,0,0,0.1)", "textAlign": "center", "height": "100%",
                },
            )
        ],
        style=display_style
    )