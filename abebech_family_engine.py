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
    
    # Add parents for your generation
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
    
    # Add cousin parents (distributed among aunts/uncle)
    for cousin in [fikir, bereket_cousin, eyerus]:
        cousin.add_parent(muluken)
    for cousin in [fentahun, helen]:
        cousin.add_parent(lingersh)
    for cousin in [habtamu, meaza, yeshihareg]:
        cousin.add_parent(banchayehu)
    
    habtamu.set_spouse(daniel)
    meaza.set_spouse(daniel)
    yeshihareg.set_spouse(bewket)
    
    # Cousin children
    soliyana = family.add_person("Soliyana", 3, "Female")
    abrham = family.add_person("Abrham", 1, "Male")
    
    soliyana.add_parent(meaza)
    soliyana.add_parent(daniel)
    abrham.add_parent(yeshihareg)
    abrham.add_parent(bewket)
    
    return family

def main():
    family = create_abebech_family()
    
    print("=== ABEBECH'S FAMILY RELATIONSHIP ENGINE ===\n")
    
    print("RELATIONSHIPS TO ABEBECH:")
    print("-" * 40)
    
    key_relationships = [
        "Atsede", "Gashe", "Genet", "Girma", "Muluken", "Lingersh", "Banchayehu",
        "Trngo", "Getachew", "Senayit", "Sndu", "Alemwork", "Mulusew", "Tenaw",
        "Fikir", "Eyerus", "Fentahun", "Helen", "Habtamu", "Meaza", "Yeshihareg"
    ]
    
    for person in key_relationships:
        if person in family.people:
            rel = family.get_relationship(person, "Abebech")
            age = family.people[person].age
            print(f"{person:12} (age {age:2d}) -> Abebech: {rel}")
    
    print(f"\nFAMILY STATISTICS:")
    print(f"Total family members: {len(family.people)}")
    print(f"Abebech's siblings: {len([p for p in family.people.values() if family.get_relationship(p.name, 'Abebech') == 'Sibling'])}")
    print(f"Abebech's cousins: {len([p for p in family.people.values() if family.get_relationship(p.name, 'Abebech') == 'Cousin'])}")

if __name__ == "__main__":
    main()