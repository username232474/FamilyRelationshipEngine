class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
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

class AbebechFamilyEngine:
    def __init__(self):
        self.people = {}

    def add_person(self, name, age, gender):
        person = Person(name, age, gender)
        self.people[name] = person
        return person

    def get_relationship(self, name1, name2):
        p1, p2 = self.people.get(name1), self.people.get(name2)
        if not p1 or not p2 or p1 == p2:
            return "Self" if p1 == p2 else "Unknown"
        
        if p1.spouse == p2: return "Spouse"
        if p2 in p1.children: return "Child"
        if p1 in p2.children: return "Parent"
        if self._are_siblings(p1, p2): return "Sibling"
        if self._is_grandparent(p1, p2): return "Grandchild"
        if self._is_grandparent(p2, p1): return "Grandparent"
        if self._is_uncle_aunt(p1, p2): return "Nephew/Niece"
        if self._is_uncle_aunt(p2, p1): return "Uncle/Aunt"
        if self._are_cousins(p1, p2): return "Cousin"
        return "Relative"

    def _are_siblings(self, p1, p2):
        return p1.parents and p2.parents and any(parent in p2.parents for parent in p1.parents)

    def _is_grandparent(self, grandparent, grandchild):
        return any(parent in grandparent.children for parent in grandchild.parents)

    def _is_uncle_aunt(self, uncle, nephew):
        return any(self._are_siblings(uncle, parent) for parent in nephew.parents)

    def _are_cousins(self, p1, p2):
        return any(self._are_siblings(parent1, parent2) 
                  for parent1 in p1.parents for parent2 in p2.parents)

    def get_all_names(self):
        return list(self.people.keys())

def create_abebech_family():
    family = AbebechFamilyEngine()
    
    # Grandparents
    atsede = family.add_person("Atsede", 72, "Female")
    gashe = family.add_person("Gashe", 75, "Male")
    atsede.set_spouse(gashe)
    
    # Parents generation
    genet = family.add_person("Genet", 45, "Female")
    girma = family.add_person("Girma", 50, "Male")
    lingersh = family.add_person("Lingersh", 40, "Female")
    banchayehu = family.add_person("Banchayehu", 38, "Female")
    muluken = family.add_person("Muluken", 52, "Male")
    
    genet.add_parent(atsede)
    genet.add_parent(gashe)
    lingersh.add_parent(atsede)
    lingersh.add_parent(gashe)
    banchayehu.add_parent(atsede)
    banchayehu.add_parent(gashe)
    muluken.add_parent(atsede)
    muluken.add_parent(gashe)
    genet.set_spouse(girma)
    
    # Your generation
    abebech = family.add_person("Abebech", 21, "Female")
    trngo = family.add_person("Trngo", 30, "Female")
    samuel = family.add_person("Samuel", 34, "Male")
    senayit = family.add_person("Senayit", 26, "Female")
    sndu = family.add_person("Sndu", 18, "Female")
    alemwork = family.add_person("Alemwork", 13, "Female")
    getachew = family.add_person("Getachew", 28, "Male")
    seged = family.add_person("Seged", 25, "Female")
    mulusew = family.add_person("Mulusew", 15, "Male")
    tenaw = family.add_person("Tenaw", 5, "Male")
    
    for child in [abebech, trngo, senayit, sndu, alemwork, getachew, mulusew, tenaw]:
        child.add_parent(genet)
        child.add_parent(girma)
    
    trngo.set_spouse(samuel)
    getachew.set_spouse(seged)
    
    # Children
    solomon = family.add_person("Solomon", 5, "Male")
    bereket_child = family.add_person("Bereket", 12, "Male")
    yohannis = family.add_person("Yohannis", 1, "Male")
    
    solomon.add_parent(trngo)
    solomon.add_parent(samuel)
    bereket_child.add_parent(getachew)
    bereket_child.add_parent(seged)
    yohannis.add_parent(getachew)
    yohannis.add_parent(seged)
    
    # Cousins
    fikir = family.add_person("Fikir", 15, "Male")
    bereket_cousin = family.add_person("Bereket_cousin", 5, "Male")
    eyerus = family.add_person("Eyerus", 18, "Female")
    fentahun = family.add_person("Fentahun", 20, "Male")
    helen = family.add_person("Helen", 12, "Female")
    habtamu = family.add_person("Habtamu", 26, "Female")
    daniel = family.add_person("Daniel", 28, "Male")
    meaza = family.add_person("Meaza", 23, "Female")
    yeshihareg = family.add_person("Yeshihareg", 24, "Female")
    bewket = family.add_person("Bewket", 28, "Male")
    
    for cousin in [fikir, bereket_cousin, eyerus]:
        cousin.add_parent(muluken)
    for cousin in [fentahun, helen]:
        cousin.add_parent(lingersh)
    for cousin in [habtamu, meaza, yeshihareg]:
        cousin.add_parent(banchayehu)
    
    meaza.set_spouse(daniel)
    yeshihareg.set_spouse(bewket)
    
    soliyana = family.add_person("Soliyana", 3, "Female")
    abrham = family.add_person("Abrham", 1, "Male")
    
    soliyana.add_parent(meaza)
    soliyana.add_parent(daniel)
    abrham.add_parent(yeshihareg)
    abrham.add_parent(bewket)
    
    return family

def show_menu():
    print("\n=== ABEBECH'S FAMILY RELATIONSHIP ENGINE ===")
    print("1. Show all relationships to Abebech")
    print("2. Check relationship between two people")
    print("3. Show family member details")
    print("4. Add new family member")
    print("5. Show family statistics")
    print("6. Exit")

def get_person_input(family, prompt):
    while True:
        name = input(f"{prompt}: ").strip()
        if name in family.people:
            return name
        print(f"Person '{name}' not found. Available names:")
        names = family.get_all_names()
        for i, n in enumerate(names, 1):
            print(f"{i:2d}. {n}")
        
        try:
            choice = int(input("Enter number or type name again: "))
            if 1 <= choice <= len(names):
                return names[choice-1]
        except ValueError:
            continue

def add_new_member(family):
    print("\nAdd New Family Member:")
    name = input("Name: ").strip()
    
    while True:
        try:
            age = int(input("Age: "))
            break
        except ValueError:
            print("Please enter a valid age number")
    
    while True:
        gender = input("Gender (Male/Female): ").strip().title()
        if gender in ["Male", "Female"]:
            break
        print("Please enter 'Male' or 'Female'")
    
    new_person = family.add_person(name, age, gender)
    
    add_parents = input("Add parents? (y/n): ").lower() == 'y'
    if add_parents:
        print("Available family members:")
        for i, member in enumerate(family.get_all_names(), 1):
            print(f"{i:2d}. {member}")
        
        parent1 = get_person_input(family, "First parent name")
        parent2 = get_person_input(family, "Second parent name")
        
        new_person.add_parent(family.people[parent1])
        new_person.add_parent(family.people[parent2])
    
    print(f"Added {name} to the family!")

def main():
    family = create_abebech_family()
    
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == "1":
            print("\nAll relationships to Abebech:")
            print("-" * 40)
            for name in sorted(family.get_all_names()):
                if name != "Abebech":
                    rel = family.get_relationship(name, "Abebech")
                    age = family.people[name].age
                    print(f"{name:12} (age {age:2d}) -> Abebech: {rel}")
        
        elif choice == "2":
            print("\nCheck relationship between two people:")
            person1 = get_person_input(family, "First person")
            person2 = get_person_input(family, "Second person")
            rel = family.get_relationship(person1, person2)
            print(f"\n{person1} -> {person2}: {rel}")
        
        elif choice == "3":
            person = get_person_input(family, "Enter person name")
            p = family.people[person]
            print(f"\n{person} Details:")
            print(f"Age: {p.age}, Gender: {p.gender}")
            print(f"Parents: {[parent.name for parent in p.parents]}")
            print(f"Children: {[child.name for child in p.children]}")
            print(f"Spouse: {p.spouse.name if p.spouse else 'None'}")
        
        elif choice == "4":
            add_new_member(family)
        
        elif choice == "5":
            print(f"\nFamily Statistics:")
            print(f"Total members: {len(family.people)}")
            siblings = [p for p in family.people.values() if family.get_relationship(p.name, 'Abebech') == 'Sibling']
            cousins = [p for p in family.people.values() if family.get_relationship(p.name, 'Abebech') == 'Cousin']
            print(f"Abebech's siblings: {len(siblings)}")
            print(f"Abebech's cousins: {len(cousins)}")
        
        elif choice == "6":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice! Please enter 1-6.")

if __name__ == "__main__":
    main()