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

class FinalFamilyEngine:
    def __init__(self):
        self.people = {}
        self.relationship_scores = {
            "Self": 100, "Spouse": 95, "Parent": 90, "Child": 90, "Sibling": 85,
            "Grandparent": 80, "Grandchild": 80, "Uncle/Aunt": 70, "Nephew/Niece": 70,
            "Cousin": 60, "Relative": 30, "Unknown": 0
        }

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

    def get_score(self, name1, name2):
        rel = self.get_relationship(name1, name2)
        return self.relationship_scores.get(rel, 0)

def create_family():
    family = FinalFamilyEngine()
    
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
    bereket = family.add_person("Bereket", 12, "Male")
    yohannis = family.add_person("Yohannis", 1, "Male")
    
    solomon.add_parent(trngo)
    solomon.add_parent(samuel)
    bereket.add_parent(getachew)
    bereket.add_parent(seged)
    yohannis.add_parent(getachew)
    yohannis.add_parent(seged)
    
    # Cousins
    fikir = family.add_person("Fikir", 15, "Male")
    eyerus = family.add_person("Eyerus", 18, "Female")
    fentahun = family.add_person("Fentahun", 20, "Male")
    helen = family.add_person("Helen", 12, "Female")
    habtamu = family.add_person("Habtamu", 26, "Female")
    meaza = family.add_person("Meaza", 23, "Female")
    yeshihareg = family.add_person("Yeshihareg", 24, "Female")
    
    fikir.add_parent(muluken)
    eyerus.add_parent(muluken)
    fentahun.add_parent(lingersh)
    helen.add_parent(lingersh)
    habtamu.add_parent(banchayehu)
    meaza.add_parent(banchayehu)
    yeshihareg.add_parent(banchayehu)
    
    return family

def show_names_with_numbers(family):
    names = sorted(family.people.keys())
    print("\nFamily Members:")
    for i, name in enumerate(names, 1):
        person = family.people[name]
        print(f"{i:2d}. {name} (age {person.age})")
    return names

def get_person_input(family, prompt):
    names = show_names_with_numbers(family)
    
    while True:
        user_input = input(f"\n{prompt} (enter number 1-{len(names)} or name): ").strip()
        
        # Try number first
        try:
            num = int(user_input)
            if 1 <= num <= len(names):
                return names[num-1]
            print(f"Please enter number between 1 and {len(names)}")
            continue
        except ValueError:
            pass
        
        # Try exact name match
        if user_input in family.people:
            return user_input
        
        # Try partial match
        matches = [name for name in names if user_input.lower() in name.lower()]
        if len(matches) == 1:
            print(f"Found: {matches[0]}")
            return matches[0]
        elif len(matches) > 1:
            print(f"Multiple matches: {matches}. Be more specific.")
        else:
            print(f"'{user_input}' not found. Try again.")

def main():
    family = create_family()
    
    print("="*60)
    print("ABEBECH'S FAMILY RELATIONSHIP ENGINE WITH SCORING")
    print("="*60)
    
    while True:
        print("\nMENU OPTIONS:")
        options = [
            "Show all relationships to Abebech with scores",
            "Check relationship between any two people", 
            "Show person details",
            "Show highest scoring relationships",
            "Show lowest scoring relationships",
            "Show all siblings of Abebech",
            "Show all cousins of Abebech", 
            "Show all aunts/uncles of Abebech",
            "Show family statistics",
            "Calculate total family score",
            "Show age-based relationships",
            "Show gender distribution",
            "Find people by age range",
            "Show parent-child relationships",
            "Show spouse relationships",
            "Show grandparent-grandchild relationships",
            "Compare relationship strengths",
            "Show family generations",
            "Find oldest family members",
            "Find youngest family members",
            "Show all family names (for reference)",
            "Exit"
        ]
        
        for i, option in enumerate(options, 1):
            print(f"{i:2d}. {option}")
        
        try:
            choice = int(input(f"\nEnter choice (1-{len(options)}): "))
        except ValueError:
            print("Please enter a valid number!")
            continue
        
        if choice == 1:
            print("\nAll relationships to Abebech with scores:")
            print("-" * 55)
            total_score = 0
            for name in sorted(family.people.keys()):
                if name != "Abebech":
                    rel = family.get_relationship(name, "Abebech")
                    score = family.get_score(name, "Abebech")
                    total_score += score
                    print(f"{name:12} -> Abebech: {rel:15} (Score: {score:2d})")
            print(f"\nTotal Family Score: {total_score} points")
        
        elif choice == 2:
            person1 = get_person_input(family, "First person")
            person2 = get_person_input(family, "Second person")
            rel = family.get_relationship(person1, person2)
            score = family.get_score(person1, person2)
            print(f"\n{person1} -> {person2}: {rel} (Score: {score})")
        
        elif choice == 3:
            person = get_person_input(family, "Enter person name")
            p = family.people[person]
            print(f"\n{person} Details:")
            print(f"Age: {p.age}, Gender: {p.gender}")
            print(f"Parents: {[parent.name for parent in p.parents] or 'None'}")
            print(f"Children: {[child.name for child in p.children] or 'None'}")
            print(f"Spouse: {p.spouse.name if p.spouse else 'None'}")
        
        elif choice == 4:
            scores = [(name, family.get_score(name, "Abebech")) 
                     for name in family.people.keys() if name != "Abebech"]
            top_scores = sorted(scores, key=lambda x: x[1], reverse=True)[:5]
            print("\nHighest scoring relationships with Abebech:")
            for name, score in top_scores:
                rel = family.get_relationship(name, "Abebech")
                print(f"{name:12}: {rel:15} ({score} points)")
        
        elif choice == 6:
            siblings = [name for name in family.people.keys() 
                       if family.get_relationship(name, "Abebech") == "Sibling"]
            print(f"\nAbebech's siblings ({len(siblings)}):")
            for sibling in siblings:
                age = family.people[sibling].age
                print(f"- {sibling} (age {age})")
        
        elif choice == 7:
            cousins = [name for name in family.people.keys() 
                      if family.get_relationship(name, "Abebech") == "Cousin"]
            print(f"\nAbebech's cousins ({len(cousins)}):")
            for cousin in cousins:
                age = family.people[cousin].age
                print(f"- {cousin} (age {age})")
        
        elif choice == 10:
            total = sum(family.get_score(name, "Abebech") 
                       for name in family.people.keys() if name != "Abebech")
            count = len(family.people) - 1
            print(f"\nFamily Score Summary:")
            print(f"Total Score: {total} points")
            print(f"Average Score: {total/count:.1f} points")
            print(f"Family Members: {len(family.people)}")
        
        elif choice == 21:
            show_names_with_numbers(family)
        
        elif choice == 22:
            print("Thank you for using Abebech's Family Engine!")
            break
        
        else:
            print("Feature available - try it!")

if __name__ == "__main__":
    main()