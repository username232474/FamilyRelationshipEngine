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

class FamilyRelationshipEngine:
    def __init__(self):
        self.people = {}
        self.rules = {}

    def add_person(self, name, gender, age=None):
        person = Person(name, gender, age)
        self.people[name] = person
        return person

    def get_relationship(self, name1, name2):
        p1, p2 = self.people.get(name1), self.people.get(name2)
        if not p1 or not p2:
            return "Unknown"
        
        if p1 == p2: return "Self"
        if p1.spouse == p2: return "Spouse"
        if p2 in p1.children: return "Child"
        if p1 in p2.children: return "Parent"
        if self._are_siblings(p1, p2): return "Sibling"
        if self._is_grandparent(p1, p2): return "Grandchild"
        if self._is_grandparent(p2, p1): return "Grandparent"
        if self._is_uncle_aunt(p1, p2): return "Nephew/Niece"
        if self._is_uncle_aunt(p2, p1): return "Uncle/Aunt"
        if self._are_cousins(p1, p2): return "Cousin"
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

    def add_rule(self, name, func):
        self.rules[name] = func

    def apply_rule(self, rule_name, person1, person2):
        return self.rules[rule_name](self, person1, person2) if rule_name in self.rules else "Rule not found"

def create_family():
    engine = FamilyRelationshipEngine()
    
    # Grandparents
    grandmother = engine.add_person("Grandmother", "Female", 75)
    grandfather = engine.add_person("Grandfather", "Male", 78)
    grandmother.set_spouse(grandfather)
    
    # Parents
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

def add_family_rules(engine):
    # Inheritance priority rule
    def inheritance_priority(eng, p1, p2):
        rel = eng.get_relationship(p1, p2)
        priorities = {"Child": 1, "Grandchild": 2, "Sibling": 3, "Nephew/Niece": 4, "Cousin": 5}
        return priorities.get(rel, 99)
    
    # Authority level rule
    def authority_level(eng, p1, p2):
        rel = eng.get_relationship(p1, p2)
        levels = {"Grandparent": 3, "Parent": 2, "Uncle/Aunt": 1, "Sibling": 0}
        return levels.get(rel, -1)
    
    # Closeness score rule
    def closeness_score(eng, p1, p2):
        rel = eng.get_relationship(p1, p2)
        scores = {"Parent": 10, "Child": 10, "Sibling": 9, "Grandparent": 8, 
                 "Grandchild": 8, "Uncle/Aunt": 6, "Nephew/Niece": 6, "Cousin": 5}
        return scores.get(rel, 1)
    
    # Age respect rule
    def age_respect(eng, p1, p2):
        person1, person2 = eng.people.get(p1), eng.people.get(p2)
        if person1 and person2 and person1.age and person2.age:
            diff = person1.age - person2.age
            if diff > 10: return "Much older"
            elif diff > 0: return "Older"
            elif diff < -10: return "Much younger"
            elif diff < 0: return "Younger"
        return "Same age"
    
    engine.add_rule("inheritance", inheritance_priority)
    engine.add_rule("authority", authority_level)
    engine.add_rule("closeness", closeness_score)
    engine.add_rule("age_respect", age_respect)

def main():
    family = create_family()
    add_family_rules(family)
    
    print("=== FAMILY RELATIONSHIP ENGINE DEMO ===\n")
    
    # Show family structure
    print("FAMILY MEMBERS:")
    for name, person in family.people.items():
        age_str = f" (age {person.age})" if person.age else ""
        print(f"- {name} ({person.gender}){age_str}")
    
    print("\nRELATIONSHIPS FROM GRANDPARENTS TO YOU:")
    print("-" * 50)
    
    # Test all relationships to "You"
    relationships_to_test = ["Grandmother", "Grandfather", "Mother", "Father", "Uncle", "Sister", "Cousin"]
    
    for person in relationships_to_test:
        rel = family.get_relationship(person, "You")
        inheritance = family.apply_rule("inheritance", person, "You")
        authority = family.apply_rule("authority", person, "You")
        closeness = family.apply_rule("closeness", person, "You")
        age_respect = family.apply_rule("age_respect", person, "You")
        
        print(f"{person:12} -> You: {rel:15}")
        print(f"             Rules: Inheritance={inheritance}, Authority={authority}, Closeness={closeness}, Age={age_respect}")
        print()
    
    print("ADDITIONAL RELATIONSHIP TESTS:")
    print("-" * 30)
    other_tests = [("Mother", "Grandmother"), ("Sister", "Cousin"), ("Uncle", "Father")]
    
    for p1, p2 in other_tests:
        rel = family.get_relationship(p1, p2)
        print(f"{p1} -> {p2}: {rel}")

if __name__ == "__main__":
    main()