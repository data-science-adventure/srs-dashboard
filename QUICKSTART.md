# Quick Start Guide

## Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python network_graph_app.py
```

### Step 3: Open Your Browser
Navigate to: **http://127.0.0.1:8050**

---

## What You'll See

### Dashboard Components
1. **Header**: Application title
2. **Filters**: Four filter controls
   - Source filter (top left)
   - Project ID filter (top right)
   - Entity Label filter - multi-select (bottom left)
   - Relation Type filter - multi-select (bottom right)
3. **Dashboard Metrics**: Real-time analytics
   - Metric cards showing total nodes and relations
   - Bar chart: Nodes per entity label
   - Bar chart: Relations per type
4. **Graph**: Interactive network visualization
5. **Footer**: Data statistics

### How to Use

#### Filtering
- **Source & Project**: Select values from dropdowns to filter documents
- **Entity Labels**: Multi-select to show only specific entity types
  - Click to select/deselect individual labels
  - Use "x" to remove selected items
  - All labels selected by default
- **Relation Types**: Multi-select to show only specific relationships
  - Click to select/deselect individual types
  - Use "x" to remove selected items
  - All types selected by default
- Choose "All" for Source/Project to see all data
- Filters update the graph automatically and work together

#### Interacting with the Graph
- **Zoom**: Scroll with mouse wheel
- **Pan**: Click and drag
- **View Details**: Hover over nodes and edges

#### Using the Dashboard Metrics
- **Metric Cards**: Show real-time counts
  - Blue card: Total number of nodes currently visible
  - Red card: Total number of relations currently visible
- **Bar Charts**: Visual distributions
  - Left chart: Shows how many nodes exist for each entity label
  - Right chart: Shows how many relations exist for each type
  - Both charts update instantly when filters change
- **Colors**: Node chart colors match the network graph for easy correlation

#### Reading the Graph
- **Nodes** (circles): Represent entities
  - Color = Entity type/label
  - Label = Entity name
  - Size indicates importance
- **Edges** (arrows): Represent relationships
  - Direction shows relationship flow
  - Text label shows relationship type
  - Hover to see relationship type tooltip

---

## Using Your Own Data

### Option 1: Replace Sample File
1. Name your file: `srs-random-sample-annotated.jsonl`
2. Place it in the same directory as `network_graph_app.py`
3. Run the application

### Option 2: Specify Custom File
Edit `network_graph_app.py`:
```python
# At the bottom of the file, change:
app = NetworkGraphApp(jsonl_file="your-file-name.jsonl")
```

---

## Data Format Checklist

Your JSONL file should have:
- ✅ One JSON object per line
- ✅ Each object has `source` and `project_id`
- ✅ Each object has an `entities` array
- ✅ Each object has a `relations` array
- ✅ Entity IDs are unique
- ✅ Relation `from_id` and `to_id` match entity IDs

Example line:
```json
{"id": 1, "text": "...", "source": "blog", "project_id": "proj1", "type": "article", "entities": [{"id": 1, "label": "Tech", "text": "AI", "certainty": 0.95}], "relations": [{"id": 1, "from_id": 1, "to_id": 2, "type": "uses"}]}
```

---

## Troubleshooting Quick Fixes

### Graph is Empty
- ✅ Check both filters are not excluding all data
- ✅ Verify your JSONL has entities and relations
- ✅ Look at browser console for errors (F12)

### Application Won't Start
- ✅ Install dependencies: `pip install -r requirements.txt`
- ✅ Check Python version: `python --version` (need 3.8+)
- ✅ Try: `pip install --upgrade pip`

### Port Already in Use
Change the port in `network_graph_app.py`:
```python
app.run(debug=True, port=8080)  # Use different port
```

---

## Sample Data Included

If `srs-random-sample-annotated.jsonl` is not found, the app creates sample data automatically. This lets you:
- Test the application immediately
- See how the graph looks
- Understand the data format

---

## Next Steps

1. ✅ Run the app with sample data
2. ✅ Explore the interactive features
3. ✅ Prepare your own JSONL file
4. ✅ Load your data and analyze

For detailed documentation, see **README.md**

---

## Common Use Cases

### Research Analysis
- Visualize entity relationships in academic papers
- Track concept evolution across documents
- Identify knowledge clusters

### Data Science Projects
- Explore feature relationships
- Visualize data pipelines
- Map system architectures

### Content Analysis
- Analyze document themes
- Track entity mentions
- Map information flow

---

## Tips for Best Results

1. **Meaningful Labels**: Use clear, descriptive entity labels
2. **Quality Data**: Ensure high certainty scores
3. **Consistent IDs**: Keep entity IDs consistent across documents
4. **Logical Relations**: Use specific relationship types
5. **Filter Strategically**: Use filters to focus on relevant subsets

---

## Need Help?

- Check **README.md** for full documentation
- Review **network_graph_app.py** code comments
- Examine **srs-random-sample-annotated.jsonl** for data examples
- Verify data schema matches requirements

Happy Visualizing! 🎨📊
