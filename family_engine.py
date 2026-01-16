class Person:
    def __init__(self, name, gender, generation):
        self.name = name
        self.gender = gender
        self.generation = generation
        self.parents = []
        self.children = []
        self.spouse = None

    def add_parent(self, parent):
        self.parents.append(parent)
        parent.children.append(self)

    def set_spouse(self, spouse):
        self.spouse = spouse
        spouse.spouse = self

class FamilyTree:
    def __init__(self):
        self.members = {}

    def add_person(self, name, gender, generation):
        person = Person(name, gender, generation)
        self.members[name] = person
        return person

    def get_relationship(self, person1_name, person2_name):
        person1 = self.members.get(person1_name)
        person2 = self.members.get(person2_name)
        
        if not person1 or not person2:
            return "Unknown relationship"

        # Same person
        if person1 == person2:
            return "Self"

        # Spouse
        if person1.spouse == person2:
            return "Spouse"

        # Parent-Child
        if person2 in person1.children:
            return "Child"
        if person1 in person2.children:
            return "Parent"

        # Siblings
        if person1.parents and person2.parents:
            if any(p in person2.parents for p in person1.parents):
                return "Sibling"

        # Grandparent-Grandchild
        for parent in person1.parents:
            if person2 in parent.children:
                return "Grandchild"
        for parent in person2.parents:
            if person1 in parent.children:
                return "Grandparent"

        # Uncle/Aunt - Nephew/Niece
        for parent in person1.parents:
            for sibling in parent.children:
                if sibling != person1 and person2 in sibling.children:
                    return "Nephew/Niece"
        
        for parent in person2.parents:
            for sibling in parent.children:
                if sibling != person2 and person1 in sibling.children:
                    return "Uncle/Aunt"

        return "Distant relative"

def create_family():
    family = FamilyTree()
    
    # Generation 0 (Grandparents)
    grandmother = family.add_person("Grandmother", "Female", 0)
    grandfather = family.add_person("Grandfather", "Male", 0)
    grandmother.set_spouse(grandfather)
    
    # Generation 1 (Parents)
    mother = family.add_person("Mother", "Female", 1)
    father = family.add_person("Father", "Male", 1)
    mother.add_parent(grandmother)
    mother.add_parent(grandfather)
    mother.set_spouse(father)
    
    # Generation 1 (Uncle/Aunt)
    uncle = family.add_person("Uncle", "Male", 1)
    uncle.add_parent(grandmother)
    uncle.add_parent(grandfather)
    
    # Generation 2 (You and siblings)
    you = family.add_person("You", "Male", 2)  # Change gender as needed
    sister = family.add_person("Sister", "Female", 2)
    cousin = family.add_person("Cousin", "Male", 2)
    
    you.add_parent(mother)
    you.add_parent(father)
    sister.add_parent(mother)
    sister.add_parent(father)
    cousin.add_parent(uncle)
    
    return family

def main():
    family = create_family()
    
    print("=== FAMILY RELATIONSHIP ENGINE ===\n")
    
    # Test relationships
    relationships = [
        ("You", "Grandmother"),
        ("You", "Grandfather"),
        ("You", "Mother"),
        ("You", "Father"),
        ("You", "Sister"),
        ("You", "Uncle"),
        ("You", "Cousin"),
        ("Mother", "Grandmother"),
        ("Uncle", "Grandfather"),
        ("Sister", "Mother")
    ]
    
    for person1, person2 in relationships:
        relationship = family.get_relationship(person1, person2)
        print(f"{person1} -> {person2}: {relationship}")

if __name__ == "__main__":
    main()