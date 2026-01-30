# Interactive Network Graph Visualization Dashboard

A powerful Python Dash application that creates interactive network graphs from JSONL (JSON Lines) files, featuring dynamic filtering, color-coded entities, and relationship visualization.

## Features

### Core Functionality
- **JSONL Processing**: Reads and processes JSON Lines files line-by-line
- **Entity Extraction**: Automatically extracts entities as graph nodes
- **Relationship Mapping**: Maps relations between entities as directed edges
- **Interactive Visualization**: Zoom, pan, and hover for detailed information
- **Real-time Dashboard**: Comprehensive metrics that update with filters

### Interactive Features
- **Dynamic Filtering**: Filter by source, project_id, entity labels, and relation types
- **Multi-select Filters**: Select multiple entity labels and relation types simultaneously
- **Color-Coded Nodes**: Entities grouped by label type with distinct colors
- **Hover Tooltips**: Display node text, label, and certainty on hover
- **Edge Labels**: Relationship types displayed as text labels on edges
- **Edge Hover**: Show relationship types on edge hover
- **Directed Edges**: Visual arrows indicate relationship direction

### Dashboard Metrics
- **Metric Cards**: 
  - Total Nodes count (updates in real-time with filters)
  - Total Relations count (updates in real-time with filters)
- **Bar Charts**:
  - Nodes per Entity Label (color-matched with network graph)
  - Relations per Relation Type
- **Live Updates**: All metrics automatically update when any filter changes

### Visualization
- **Light Theme**: Clean white background with subtle grey grid
- **NetworkX Layout**: Spring layout for optimal node positioning
- **Plotly Graphics**: High-quality interactive charts
- **Responsive Design**: Scales to different screen sizes

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone or download the files**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

Required packages:
- dash>=2.14.0
- plotly>=5.18.0
- pandas>=2.1.0
- networkx>=3.2

## Data Schema

The application expects JSONL files with the following structure:

```json
{
  "id": 1,
  "text": "Sample text content",
  "source": "source_name",
  "project_id": "project_identifier",
  "type": "document_type",
  "entities": [
    {
      "id": 1,
      "label": "Entity_Category",
      "text": "Entity_Name",
      "certainty": 0.95
    }
  ],
  "relations": [
    {
      "id": 1,
      "from_id": 1,
      "to_id": 2,
      "type": "relationship_type"
    }
  ]
}
```

### Field Descriptions

- **id** (int): Unique document identifier
- **text** (string): Document text content
- **source** (string): Source of the document (used for filtering)
- **project_id** (string): Project identifier (used for filtering)
- **type** (string): Document type classification
- **entities** (array): List of extracted entities
  - **id** (int): Unique entity identifier
  - **label** (string): Entity category (used for color coding)
  - **text** (string): Entity name/text (displayed as node label)
  - **certainty** (float): Confidence score (0.0 to 1.0)
- **relations** (array): List of relationships between entities
  - **id** (int): Unique relation identifier
  - **from_id** (int): Source entity ID
  - **to_id** (int): Target entity ID
  - **type** (string): Relationship type (displayed on edge hover)

## Usage

### Basic Usage

1. **Prepare your data**: Place your JSONL file in the same directory as the script and name it `srs-random-sample-annotated.jsonl`, or modify the filename in the script.

2. **Run the application**:
```bash
python network_graph_app.py
```

3. **Access the dashboard**: Open your browser and navigate to:
```
http://127.0.0.1:8050
```

### Custom Configuration

#### Change Data File
Modify the file path when creating the app:
```python
app = NetworkGraphApp(jsonl_file="your-custom-file.jsonl")
```

#### Change Port
Modify the port when running:
```python
app.run(debug=True, port=8080)
```

#### Disable Debug Mode
For production use:
```python
app.run(debug=False, port=8050)
```

## Application Structure

### Main Components

1. **NetworkGraphApp Class**
   - `load_jsonl()`: Loads and parses JSONL data
   - `extract_nodes_edges()`: Extracts nodes and edges from filtered data
   - `get_all_entity_labels()`: Retrieves unique entity labels for filters
   - `get_all_relation_types()`: Retrieves unique relation types for filters
   - `create_network_graph()`: Builds the Plotly network visualization
   - `setup_app()`: Configures the Dash layout and callbacks

2. **Dash Layout**
   - Header section
   - Filter dropdowns (Source, Project ID, Entity Labels, Relation Types)
   - Dashboard metrics section with cards and charts
   - Network graph visualization
   - Footer with data statistics

3. **Callbacks**
   - `update_all_components()`: Dynamically updates graph, metrics, and charts based on filter selections

## Interactive Features Guide

### Filtering
- **Source Filter**: Select "All" or specific source to filter documents
- **Project ID Filter**: Select "All" or specific project to filter documents
- **Entity Label Filter**: Multi-select dropdown to show only specific entity types
  - All labels are selected by default
  - Deselect labels to hide those entity types from the graph
  - Only edges connecting visible nodes will be shown
- **Relation Type Filter**: Multi-select dropdown to show only specific relationship types
  - All relation types are selected by default
  - Deselect relation types to hide those edges from the graph
  - Only nodes connected by visible edges will be shown
- Filters work together and can be combined for precise visualization

### Dashboard Metrics
- **Total Nodes Card**: Displays the current count of nodes after filters are applied
- **Total Relations Card**: Displays the current count of relations after filters are applied
- **Nodes per Label Chart**: Bar chart showing distribution of entities by label
  - Bars are color-matched with the network graph
  - Updates dynamically with filters
  - Sorted by count (descending)
- **Relations per Type Chart**: Bar chart showing distribution of relationships by type
  - Updates dynamically with filters
  - Sorted by count (descending)

### Graph Interaction
- **Zoom**: Use mouse wheel or pinch gestures
- **Pan**: Click and drag the graph
- **Hover**: Move mouse over nodes to see:
  - Entity name
  - Entity type (label)
  - Certainty score
- **Edge Hover**: Shows relationship type

### Legend
- Click legend items to show/hide entity categories
- Color-coded by entity label for easy identification

## Visualization Details

### Node Representation
- **Size**: Fixed at 20 pixels
- **Color**: Determined by entity label (automatic color assignment)
- **Label**: Entity text displayed above node
- **Border**: White outline for clarity

### Edge Representation
- **Style**: Directed arrows
- **Color**: Grey (#888)
- **Width**: 1.5 pixels
- **Labels**: Relation type displayed as text at edge midpoint
- **Hover**: Displays relationship type tooltip

### Layout Algorithm
- **Algorithm**: NetworkX spring_layout
- **Parameters**: 
  - k=2 (optimal spacing)
  - iterations=50 (layout quality)
  - seed=42 (reproducible layouts)

## Sample Data

The application includes sample data that will be created automatically if the specified JSONL file is not found. This allows you to:
- Test the application immediately
- Understand the expected data structure
- See example visualizations

## Troubleshooting

### File Not Found
If you see "File not found" message:
- Check the file path and name
- Ensure the file is in the correct directory
- Verify the file has `.jsonl` extension

### Empty Graph
If the graph appears empty:
- Check filter settings (try "All" for both filters)
- Verify your data has entities and relations
- Check console for error messages

### Installation Issues
If packages fail to install:
```bash
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

### Performance Issues
For large datasets:
- Filter data before visualization
- Consider increasing spring_layout iterations
- Reduce the number of visible nodes

## Technical Architecture

### Data Flow
1. JSONL file → pandas DataFrame
2. DataFrame → Filter by source/project
3. Filtered data → Extract nodes/edges
4. Nodes/edges → NetworkX graph
5. NetworkX graph → Spring layout coordinates
6. Coordinates → Plotly traces
7. Plotly traces → Dash graph component

### Key Libraries
- **Dash**: Web application framework
- **Plotly**: Interactive visualization
- **NetworkX**: Graph algorithms and layouts
- **Pandas**: Data manipulation

## Customization Options

### Colors
Modify the color palette in `create_network_graph()`:
```python
color_palette = px.colors.qualitative.Set2  # Change to Set1, Set3, etc.
```

### Node Size
Adjust node marker size:
```python
marker=dict(size=20, ...)  # Change 20 to desired size
```

### Layout Parameters
Fine-tune the spring layout:
```python
pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
# Adjust k (spacing), iterations (quality), or seed (randomness)
```

### Graph Height
Modify the figure height:
```python
fig.update_layout(height=700)  # Change to desired height
```

## Best Practices

1. **Data Quality**: Ensure entity IDs in relations exist in entities list
2. **Performance**: Filter large datasets before visualization
3. **Clarity**: Use descriptive entity labels and relation types
4. **Certainty**: Include certainty scores for transparency
5. **Consistency**: Maintain consistent entity IDs across documents

## License

This project is provided as-is for educational and commercial use.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Verify data schema compliance
3. Review console error messages
4. Ensure all dependencies are installed

## Future Enhancements

Potential improvements:
- Export graph as image
- Search functionality for specific nodes
- Time-based filtering
- Custom layout algorithms
- Graph statistics dashboard
- Batch processing multiple files
