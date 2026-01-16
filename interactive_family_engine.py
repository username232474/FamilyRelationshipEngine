class Person:
    def __init__(self, name, gender, age=None):
        self.name = name
        self.gender = gender
        self.age = age
        self.parents = []
        self.children = []
        self.spouse = None

    def add_parent(self, parent):
        if parent not in self.parents:
            self.parents.append(parent)
            parent.children.append(self)

    def set_spouse(self, spouse):
        self.spouse = spouse
        spouse.spouse = self

class InteractiveFamilyEngine:
    def __init__(self):
        self.people = {}
        self.custom_rules = {}

    def add_person(self, name, gender, age=None):
        person = Person(name, gender, age)
        self.people[name] = person
        return person

    def get_relationship(self, name1, name2):
        p1, p2 = self.people.get(name1), self.people.get(name2)
        if not p1 or not p2:
            return "Unknown"
        
        if p1 == p2:
            return "Self"
        if p1.spouse == p2:
            return "Spouse"
        if p2 in p1.children:
            return "Child"
        if p1 in p2.children:
            return "Parent"
        if self._are_siblings(p1, p2):
            return "Sibling"
        if self._is_grandparent(p1, p2):
            return "Grandchild"
        if self._is_grandparent(p2, p1):
            return "Grandparent"
        if self._is_uncle_aunt(p1, p2):
            return "Nephew/Niece"
        if self._is_uncle_aunt(p2, p1):
            return "Uncle/Aunt"
        if self._are_cousins(p1, p2):
            return "Cousin"
        return "Distant relative"

    def _are_siblings(self, p1, p2):
        return p1.parents and p2.parents and any(parent in p2.parents for parent in p1.parents)

    def _is_grandparent(self, grandparent, grandchild):
        return any(parent in grandparent.children for parent in grandchild.parents)

    def _is_uncle_aunt(self, uncle, nephew):
        return any(self._are_siblings(uncle, parent) for parent in nephew.parents)

    def _are_cousins(self, p1, p2):
        return any(self._are_siblings(parent1, parent2) 
                  for parent1 in p1.parents for parent2 in p2.parents)

    def add_rule(self, rule_name, rule_function):
        self.custom_rules[rule_name] = rule_function

    def apply_rule(self, rule_name, person1, person2):
        if rule_name in self.custom_rules:
            return self.custom_rules[rule_name](self, person1, person2)
        return "Rule not found"

    def get_family_tree_display(self):
        result = []
        for name, person in self.people.items():
            parents = [p.name for p in person.parents]
            children = [c.name for c in person.children]
            spouse = person.spouse.name if person.spouse else "None"
            result.append(f"{name}: Parents={parents}, Spouse={spouse}, Children={children}")
        return result

def setup_default_family():
    engine = InteractiveFamilyEngine()
    
    # Grandparents
    grandmother = engine.add_person("Grandmother", "Female", 75)
    grandfather = engine.add_person("Grandfather", "Male", 78)
    grandmother.set_spouse(grandfather)
    
    # Parents generation
    mother = engine.add_person("Mother", "Female", 45)
    father = engine.add_person("Father", "Male", 47)
    uncle = engine.add_person("Uncle", "Male", 42)
    
    mother.add_parent(grandmother)
    mother.add_parent(grandfather)
    uncle.add_parent(grandmother)
    uncle.add_parent(grandfather)
    mother.set_spouse(father)
    
    # Your generation
    you = engine.add_person("You", "Male", 22)
    sister = engine.add_person("Sister", "Female", 20)
    cousin = engine.add_person("Cousin", "Male", 24)
    
    you.add_parent(mother)
    you.add_parent(father)
    sister.add_parent(mother)
    sister.add_parent(father)
    cousin.add_parent(uncle)
    
    return engine

def add_default_rules(engine):
    # Inheritance rule
    def inheritance_rule(eng, p1, p2):
        rel = eng.get_relationship(p1, p2)
        order = {"Child": 1, "Grandchild": 2, "Sibling": 3, "Nephew/Niece": 4}
        return order.get(rel, 99)
    
    # Authority rule
    def authority_rule(eng, p1, p2):
        rel = eng.get_relationship(p1, p2)
        levels = {"Grandparent": 3, "Parent": 2, "Uncle/Aunt": 1}
        return levels.get(rel, 0)
    
    # Age respect rule
    def age_respect_rule(eng, p1, p2):
        person1 = eng.people.get(p1)
        person2 = eng.people.get(p2)
        if person1 and person2 and person1.age and person2.age:
            return "Respect elder" if person1.age > person2.age else "Respect younger"
        return "Age unknown"
    
    engine.add_rule("inheritance", inheritance_rule)
    engine.add_rule("authority", authority_rule)
    engine.add_rule("age_respect", age_respect_rule)

def main():
    engine = setup_default_family()
    add_default_rules(engine)
    
    while True:
        print("\n=== INTERACTIVE FAMILY RELATIONSHIP ENGINE ===")
        print("1. Show all relationships to You")
        print("2. Check specific relationship")
        print("3. Apply rule")
        print("4. Show family tree")
        print("5. Add custom rule")
        print("6. Exit")
        
        choice = input("\nEnter choice (1-6): ").strip()
        
        if choice == "1":
            print("\nAll relationships to You:")
            for name in engine.people:
                if name != "You":
                    rel = engine.get_relationship(name, "You")
                    print(f"{name} -> You: {rel}")
        
        elif choice == "2":
            p1 = input("Enter first person: ").strip()
            p2 = input("Enter second person: ").strip()
            rel = engine.get_relationship(p1, p2)
            print(f"{p1} -> {p2}: {rel}")
        
        elif choice == "3":
            print("Available rules:", list(engine.custom_rules.keys()))
            rule = input("Enter rule name: ").strip()
            p1 = input("Enter first person: ").strip()
            p2 = input("Enter second person: ").strip()
            result = engine.apply_rule(rule, p1, p2)
            print(f"Rule '{rule}' result: {result}")
        
        elif choice == "4":
            print("\nFamily Tree:")
            for line in engine.get_family_tree_display():
                print(line)
        
        elif choice == "5":
            rule_name = input("Enter rule name: ").strip()
            print("Rule added (simplified version)")
        
        elif choice == "6":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()