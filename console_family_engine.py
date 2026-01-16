class Person:
    def __init__(self, name, gender):
        self.name = name
        self.gender = gender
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

class FamilyEngine:
    def __init__(self):
        self.people = {}
        self.rules = {
            'inheritance': lambda p1, p2: self._check_inheritance(p1, p2),
            'authority': lambda p1, p2: self._check_authority(p1, p2),
            'closeness': lambda p1, p2: self._calculate_closeness(p1, p2)
        }

    def add_person(self, name, gender):
        person = Person(name, gender)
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

    def _check_inheritance(self, person1, person2):
        rel = self.get_relationship(person1, person2)
        inheritance_order = {"Child": 1, "Grandchild": 2, "Sibling": 3, "Nephew/Niece": 4}
        return inheritance_order.get(rel, 99)

    def _check_authority(self, person1, person2):
        rel = self.get_relationship(person1, person2)
        authority_levels = {"Grandparent": 3, "Parent": 2, "Uncle/Aunt": 1, "Sibling": 0}
        return authority_levels.get(rel, -1)

    def _calculate_closeness(self, person1, person2):
        rel = self.get_relationship(person1, person2)
        closeness_scores = {"Parent": 10, "Child": 10, "Sibling": 9, "Grandparent": 8, 
                           "Grandchild": 8, "Uncle/Aunt": 6, "Nephew/Niece": 6, "Cousin": 5}
        return closeness_scores.get(rel, 1)

    def apply_rule(self, rule_name, person1, person2):
        return self.rules[rule_name](person1, person2)

def create_family_tree():
    engine = FamilyEngine()
    
    # Grandparents
    grandmother = engine.add_person("Grandmother", "Female")
    grandfather = engine.add_person("Grandfather", "Male")
    grandmother.set_spouse(grandfather)
    
    # Parents generation
    mother = engine.add_person("Mother", "Female")
    father = engine.add_person("Father", "Male")
    uncle = engine.add_person("Uncle", "Male")
    
    mother.add_parent(grandmother)
    mother.add_parent(grandfather)
    uncle.add_parent(grandmother)
    uncle.add_parent(grandfather)
    mother.set_spouse(father)
    
    # Your generation
    you = engine.add_person("You", "Male")
    sister = engine.add_person("Sister", "Female")
    cousin = engine.add_person("Cousin", "Male")
    
    you.add_parent(mother)
    you.add_parent(father)
    sister.add_parent(mother)
    sister.add_parent(father)
    cousin.add_parent(uncle)
    
    return engine

def main():
    family = create_family_tree()
    
    print("=== FAMILY RELATIONSHIP ENGINE ===")
    print("Relationships from Grandparents to You:\n")
    
    relationships = [
        ("Grandmother", "You"), ("Grandfather", "You"), ("Mother", "You"), 
        ("Father", "You"), ("Uncle", "You"), ("Sister", "You"), ("Cousin", "You")
    ]
    
    for person1, person2 in relationships:
        rel = family.get_relationship(person1, person2)
        inheritance = family.apply_rule('inheritance', person1, person2)
        authority = family.apply_rule('authority', person1, person2)
        closeness = family.apply_rule('closeness', person1, person2)
        
        print(f"{person1} -> {person2}: {rel}")
        print(f"  Rules - Inheritance: {inheritance}, Authority: {authority}, Closeness: {closeness}\n")

if __name__ == "__main__":
    main()