# Family Relationship Engine

A Python-based family relationship mapping system that tracks relationships from grandparents to yourself with scoring.

## Features

- **Relationship Mapping**: Maps family relationships from grandparents down to your generation
- **Scoring System**: Assigns scores to different relationship types for analysis
- **Multiple Relationship Types**: Supports parents, siblings, grandparents, uncles/aunts, cousins, etc.
- **PyCharm Compatible**: Designed for PyCharm IDE development

## Files

- `family_engine.py`: Basic family relationship engine with class-based structure
- `advanced_family_engine.py`: Enhanced version with scoring system and more relationship rules

## Usage

Run the basic version:
```bash
python family_engine.py
```

Run the advanced version with scoring:
```bash
python advanced_family_engine.py
```

## Relationship Scoring

- Self: 100 points
- Spouse: 95 points  
- Parent/Child: 90 points
- Sibling: 85 points
- Grandparent/Grandchild: 80 points
- Uncle/Aunt, Nephew/Niece: 70 points
- Cousin: 60 points
- Distant relative: 20 points

## Customization

You can modify the family tree structure in the `setup_family_tree()` function to match your actual family relationships.