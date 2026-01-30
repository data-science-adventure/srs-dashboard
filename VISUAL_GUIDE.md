# Dashboard Visual Layout Guide

## Complete Application Layout

```
╔══════════════════════════════════════════════════════════════════════════╗
║                                                                          ║
║            Network Graph Visualization Dashboard                        ║
║                                                                          ║
╚══════════════════════════════════════════════════════════════════════════╝

┌──────────────────────────────────────────────────────────────────────────┐
│  FILTERS SECTION                                                         │
├──────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  Filter by Source: [All ▼]        Filter by Project ID: [All ▼]        │
│                                                                          │
│  Filter by Entity Label:          Filter by Relation Type:              │
│  [Technology, Application, ...]   [includes, uses, applied_to, ...]     │
│                                                                          │
└──────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│  📊 DASHBOARD METRICS                                                    │
├──────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────────────────────┐    ┌─────────────────────────────┐   │
│  │     🔵                      │    │     🔴                      │   │
│  │   Total Nodes               │    │   Total Relations           │   │
│  │                             │    │                             │   │
│  │       127                   │    │        89                   │   │
│  │                             │    │                             │   │
│  └─────────────────────────────┘    └─────────────────────────────┘   │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  Nodes per Entity Label                                         │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  Technology     ███████████████████████ 45                     │   │
│  │  Application    ████████████ 23                                │   │
│  │  Method         ████████ 15                                    │   │
│  │  Domain         ████ 8                                         │   │
│  │  Component      ███ 6                                          │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  Relations per Type                                             │   │
│  ├─────────────────────────────────────────────────────────────────┤   │
│  │                                                                 │   │
│  │  includes       █████████████████ 32                           │   │
│  │  uses           █████████████ 28                               │   │
│  │  applied_to     ████████ 15                                    │   │
│  │  enables        ████ 10                                        │   │
│  │  implements     ██ 4                                           │   │
│  │                                                                 │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
└──────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│  🕸️ NETWORK GRAPH                                                       │
├──────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│                     ┌─────────┐                                         │
│                     │   AI    │────includes───┐                         │
│                     └─────────┘                │                         │
│                          │                      ▼                        │
│                     applied_to           ┌──────────┐                   │
│                          │               │ Deep     │                   │
│                          ▼               │ Learning │                   │
│                   ┌──────────┐           └──────────┘                   │
│                   │Healthcare│                 │                        │
│                   └──────────┘              uses                        │
│                          │                      │                        │
│                      enables                    ▼                        │
│                          │               ┌──────────┐                   │
│                          ▼               │ Neural   │                   │
│                   ┌───────────┐          │ Networks │                   │
│                   │Diagnostics│          └──────────┘                   │
│                   └───────────┘                                         │
│                                                                          │
│  [Interactive: Zoom, Pan, Hover for details]                           │
│                                                                          │
└──────────────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────────────┐
│  Data loaded from: srs-random-sample-annotated.jsonl | Total: 8 records │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## Color Scheme Reference

### Metric Cards
```
┌───────────────────────────────┐
│   Icon Color: #3498db (Blue)│
│   Background: white           │
│   Text Color: #2c3e50       │
│   Label: #7f8c8d            │
│   Shadow: rgba(0,0,0,0.1)   │
└───────────────────────────────┘

┌───────────────────────────────┐
│   Icon Color: #e74c3c (Red) │
│   Background: white           │
│   Text Color: #2c3e50       │
│   Label: #7f8c8d            │
│   Shadow: rgba(0,0,0,0.1)   │
└───────────────────────────────┘
```

### Charts
```
Nodes per Label Chart:
- Bar Colors: Match network graph (Set2 palette)
  • Technology: #66c2a5 (teal)
  • Application: #fc8d62 (orange)
  • Method: #8da0cb (purple)
  • Domain: #e78ac3 (pink)
  • Component: #a6d854 (green)

Relations per Type Chart:
- Bar Color: #e74c3c (red)
- Consistent across all bars
```

### Network Graph
```
- Background: white
- Grid: #e5e5e5 (light grey)
- Edges: #888 (grey)
- Edge Labels: #555 (dark grey)
- Node Colors: Based on entity label (Set2)
```

---

## Interactive Elements

### Metric Cards - Hover State
```
Normal State:
┌─────────────────────────┐
│  Total Nodes            │
│      127                │
└─────────────────────────┘

Hover State:
┌─────────────────────────┐
│  Total Nodes            │  ← Slightly elevated
│      127                │
└─────────────────────────┘
(Shadow increases slightly)
```

### Bar Charts - Hover
```
Technology  ████████████████████ 45
            ↑
            Tooltip: "Technology
                      Count: 45"
```

### Filter Dropdowns - Multi-select
```
Closed:
┌──────────────────────────────────┐
│ Technology, Application, Meth... │
└──────────────────────────────────┘

Open:
┌──────────────────────────────────┐
│ [×] Technology                   │
│ [×] Application                  │
│ [×] Method                       │
│ [ ] Domain                       │
│ [ ] Component                    │
└──────────────────────────────────┘
```

---

## Responsive Breakpoints

### Desktop (1200px+)
```
┌────────────┬────────────┐
│ Card 1     │  Card 2    │  ← Side by side
└────────────┴────────────┘

┌────────────┬────────────┐
│ Chart 1    │  Chart 2   │  ← Side by side
└────────────┴────────────┘
```

### Tablet (768px - 1200px)
```
┌────────────┬────────────┐
│ Card 1     │  Card 2    │  ← Still side by side
└────────────┴────────────┘

┌────────────┬────────────┐
│ Chart 1    │  Chart 2   │  ← May adjust spacing
└────────────┴────────────┘
```

### Mobile (<768px)
```
┌──────────────────────────┐
│ Card 1                   │  ← Stacked
└──────────────────────────┘

┌──────────────────────────┐
│ Card 2                   │
└──────────────────────────┘

┌──────────────────────────┐
│ Chart 1                  │  ← Stacked
└──────────────────────────┘

┌──────────────────────────┐
│ Chart 2                  │
└──────────────────────────┘
```

---

## Animation & Transitions

### Filter Change
```
1. User selects filter
   ↓
2. Brief loading (< 100ms)
   ↓
3. Numbers count up/down
   ↓
4. Bars resize with animation
   ↓
5. Graph morphs to new layout
```

### Chart Updates
- Bars: Smooth width transition (300ms)
- Numbers: Count animation (200ms)
- Colors: Instant change
- Layout: Smooth reflow

---

## Empty States

### No Data After Filtering
```
┌─────────────────────────────┐
│   Total Nodes               │
│       0                     │
└─────────────────────────────┘

┌─────────────────────────────┐
│   Total Relations           │
│       0                     │
└─────────────────────────────┘

┌──────────────────────────────┐
│  Nodes per Entity Label      │
│                              │
│    No data available         │
│                              │
└──────────────────────────────┘

┌──────────────────────────────┐
│  Relations per Type          │
│                              │
│    No data available         │
│                              │
└──────────────────────────────┘
```

---

## Typography Scale

```
Application Title:    24px bold
Section Headers:      18px bold
Card Labels:          16px normal
Card Numbers:         36px bold
Chart Titles:         18px bold
Axis Labels:          12px normal
Tooltips:             14px normal
Footer Text:          14px normal
```

---

## Spacing System

```
Section Padding:      20px
Card Padding:         25px
Card Margin:          10px (between cards)
Chart Margin:         t:60, b:60, l:60, r:20
Filter Margin:        20px (bottom)
Dashboard Margin:     30px (bottom)
```

---

## Accessibility Features

### Color Contrast
- Text on white: #2c3e50 (AAA compliant)
- Labels on white: #7f8c8d (AA compliant)
- Chart bars: High contrast colors

### Interactive Elements
- All clickable areas: Min 44px touch target
- Hover states: Visual feedback
- Focus states: Keyboard navigation support

### Screen Readers
- Semantic HTML structure
- ARIA labels on interactive elements
- Descriptive alt text for icons

---

## Data Update Flow Visualization

```
User Action (Filter Change)
        ↓
┌───────────────────────┐
│   Single Callback     │
│   Triggered           │
└───────────────────────┘
        ↓
┌───────────────────────┐
│   Filter Data         │
│   Extract Nodes       │
│   Extract Edges       │
└───────────────────────┘
        ↓
        ├──→ Total Nodes Card     (Count)
        ├──→ Total Relations Card (Count)
        ├──→ Nodes Chart         (Group & Count)
        ├──→ Relations Chart     (Group & Count)
        └──→ Network Graph       (Layout & Render)
        ↓
All Components Update Simultaneously
```

---

## Performance Indicators

### Good Performance
- Filter change → Update: < 200ms
- Chart animation: Smooth 60fps
- No flickering or jumps
- Responsive interactions

### Monitoring
- Large datasets (1000+ nodes): May slow
- Complex filters: Sequential application
- Chart rendering: Efficient Plotly

---

## Best Practices for Usage

### 1. Start Broad
```
All Filters → Default (All selected)
View: Complete dataset
Metrics: Total counts
```

### 2. Narrow Down
```
Select specific source/project
Metrics update
Focus on subset
```

### 3. Analyze
```
Review metric cards
Check distribution charts
Identify patterns
```

### 4. Explore
```
Adjust entity/relation filters
Watch metrics change
Compare distributions
```

---

This visual guide provides a complete reference for understanding the dashboard layout and design!
