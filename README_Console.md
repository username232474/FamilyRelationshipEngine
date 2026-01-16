# Console-Based Family Relationship Engine

A Python implementation of a family relationship engine that models relationships from grandparents to yourself with customizable rules.

## Features

- **Relationship Detection**: Identifies relationships like Parent, Child, Sibling, Grandparent, Uncle/Aunt, Cousin, etc.
- **Custom Rules Engine**: Apply rules for inheritance, authority, closeness, and age respect
- **Console Interface**: Simple command-line interaction
- **Extensible Design**: Easy to add new family members and rules

## Files

1. **console_family_engine.py** - Basic implementation with core relationships
2. **interactive_family_engine.py** - Interactive menu-driven version
3. **demo_family_engine.py** - Complete demonstration with all features

## Family Structure Implemented

```
Grandparents: Grandmother (75) ↔ Grandfather (78)
    ↓
Parents: Mother (45) ↔ Father (47)    Uncle (42)
    ↓                                    ↓
You (22), Sister (20)                Cousin (24)
```

## Relationship Rules

### 1. Inheritance Priority
- Child: 1 (highest priority)
- Grandchild: 2
- Sibling: 3
- Nephew/Niece: 4
- Cousin: 5

### 2. Authority Level
- Grandparent: 3 (highest authority)
- Parent: 2
- Uncle/Aunt: 1
- Sibling: 0

### 3. Closeness Score
- Parent/Child: 10 (closest)
- Sibling: 9
- Grandparent/Grandchild: 8
- Uncle/Aunt, Nephew/Niece: 6
- Cousin: 5

### 4. Age Respect
- Much older: >10 years difference
- Older: 1-10 years older
- Same age: 0 years difference
- Younger: 1-10 years younger
- Much younger: >10 years younger

## Usage

### Run Basic Version
```bash
python console_family_engine.py
```

### Run Interactive Version
```bash
python interactive_family_engine.py
```

### Run Complete Demo
```bash
python demo_family_engine.py
```

## Sample Output

```
=== FAMILY RELATIONSHIP ENGINE DEMO ===

RELATIONSHIPS FROM GRANDPARENTS TO YOU:
Grandmother  -> You: Grandchild     
             Rules: Inheritance=2, Authority=-1, Closeness=8, Age=Much older

Mother       -> You: Child          
             Rules: Inheritance=1, Authority=-1, Closeness=10, Age=Much older

Sister       -> You: Sibling        
             Rules: Inheritance=3, Authority=0, Closeness=9, Age=Younger
```

## Extending the Engine

### Add New Person
```python
new_person = engine.add_person("Name", "Gender", age)
new_person.add_parent(parent)
```

### Add Custom Rule
```python
def custom_rule(engine, person1, person2):
    # Your rule logic here
    return result

engine.add_rule("rule_name", custom_rule)
```

## Requirements

- Python 3.6+
- No external dependencies required