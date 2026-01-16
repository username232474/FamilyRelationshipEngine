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

class EnhancedFamilyEngine:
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

    def apply_rule(self, rule_name, name1, name2):
        rules = {
            "inheritance": self._inheritance_rule,
            "authority": self._authority_rule,
            "closeness": self._closeness_rule,
            "age_respect": self._age_respect_rule,
            "gender_respect": self._gender_respect_rule,
            "generation_gap": self._generation_gap_rule,
            "family_priority": self._family_priority_rule
        }
        return rules.get(rule_name, lambda x, y: "Unknown")(name1, name2)

    def _inheritance_rule(self, name1, name2):
        rel = self.get_relationship(name1, name2)
        order = {"Child": 1, "Grandchild": 2, "Sibling": 3, "Nephew/Niece": 4, "Cousin": 5}
        return order.get(rel, 99)

    def _authority_rule(self, name1, name2):
        rel = self.get_relationship(name1, name2)
        levels = {"Grandparent": 3, "Parent": 2, "Uncle/Aunt": 1, "Sibling": 0}
        return levels.get(rel, -1)

    def _closeness_rule(self, name1, name2):
        return self.get_score(name1, name2)

    def _age_respect_rule(self, name1, name2):
        p1, p2 = self.people.get(name1), self.people.get(name2)
        if p1 and p2:
            diff = p1.age - p2.age
            if diff > 15: return "Much older"
            elif diff > 5: return "Older"
            elif diff < -15: return "Much younger"
            elif diff < -5: return "Younger"
        return "Same age"

    def _gender_respect_rule(self, name1, name2):
        p1, p2 = self.people.get(name1), self.people.get(name2)
        if p1 and p2:
            if p1.gender == "Female" and p2.gender == "Male":
                return "Female to Male"
            elif p1.gender == "Male" and p2.gender == "Female":
                return "Male to Female"
        return "Same gender"

    def _generation_gap_rule(self, name1, name2):
        rel = self.get_relationship(name1, name2)
        gaps = {"Grandparent": 2, "Parent": 1, "Sibling": 0, "Child": -1, "Grandchild": -2}
        return gaps.get(rel, 0)

    def _family_priority_rule(self, name1, name2):
        rel = self.get_relationship(name1, name2)
        priorities = {"Parent": "High", "Child": "High", "Sibling": "High", 
                     "Grandparent": "Medium", "Uncle/Aunt": "Medium", "Cousin": "Low"}
        return priorities.get(rel, "None")

def create_family():
    family = EnhancedFamilyEngine()
    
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
    
    # Children and cousins (simplified)
    solomon = family.add_person("Solomon", 5, "Male")
    solomon.add_parent(trngo)
    solomon.add_parent(samuel)
    
    fikir = family.add_person("Fikir", 15, "Male")
    fikir.add_parent(muluken)
    
    return family

def show_all_names(family):
    names = sorted(family.people.keys())
    print("\nAll Family Members:")
    for i, name in enumerate(names, 1):
        person = family.people[name]
        print(f"{i:2d}. {name} (age {person.age}, {person.gender})")
    return names

def get_person_by_number_or_name(family):
    names = show_all_names(family)
    
    while True:
        choice = input("\nEnter person number or name (or 'list' to see names again): ").strip()
        
        if choice.lower() == 'list':
            names = show_all_names(family)
            continue
            
        # Try as number first
        try:
            num = int(choice)
            if 1 <= num <= len(names):
                return names[num-1]
            else:
                print(f"Please enter number between 1 and {len(names)}")
                continue
        except ValueError:
            pass
        
        # Try as name
        if choice in family.people:
            return choice
        
        # Partial name matching
        matches = [name for name in names if choice.lower() in name.lower()]
        if len(matches) == 1:
            return matches[0]
        elif len(matches) > 1:
            print(f"Multiple matches found: {matches}")
            continue
        else:
            print(f"'{choice}' not found. Try again or enter number.")

def show_menu():
    print("\n" + "="*50)
    print("ABEBECH'S ENHANCED FAMILY RELATIONSHIP ENGINE")
    print("="*50)
    options = [
        "Show all relationships to Abebech",
        "Check relationship between two people", 
        "Show family member details",
        "Add new family member",
        "Show family statistics",
        "Apply inheritance rule",
        "Apply authority rule", 
        "Apply closeness rule",
        "Apply age respect rule",
        "Apply gender respect rule",
        "Apply generation gap rule",
        "Apply family priority rule",
        "Show relationship scores",
        "Find highest scoring relationships",
        "Find lowest scoring relationships",
        "Show all siblings",
        "Show all cousins",
        "Show all grandchildren",
        "Show family tree structure",
        "Calculate total family score",
        "Compare two relationships",
        "Show age statistics",
        "Show gender distribution",
        "Exit"
    ]
    
    for i, option in enumerate(options, 1):
        print(f"{i:2d}. {option}")

def main():
    family = create_family()
    
    while True:
        show_menu()
        choice = input(f"\nEnter your choice (1-24): ").strip()
        
        if choice == "1":
            print("\nAll relationships to Abebech:")
            print("-" * 50)
            total_score = 0
            for name in sorted(family.people.keys()):
                if name != "Abebech":
                    rel = family.get_relationship(name, "Abebech")
                    score = family.get_score(name, "Abebech")
                    total_score += score
                    print(f"{name:12} -> Abebech: {rel:15} (Score: {score:2d})")
            print(f"\nTotal Relationship Score: {total_score}")
        
        elif choice == "2":
            print("\nCheck relationship between two people:")
            person1 = get_person_by_number_or_name(family)
            person2 = get_person_by_number_or_name(family)
            rel = family.get_relationship(person1, person2)
            score = family.get_score(person1, person2)
            print(f"\n{person1} -> {person2}: {rel} (Score: {score})")
        
        elif choice == "3":
            person = get_person_by_number_or_name(family)
            p = family.people[person]
            print(f"\n{person} Details:")
            print(f"Age: {p.age}, Gender: {p.gender}")
            print(f"Parents: {[parent.name for parent in p.parents]}")
            print(f"Children: {[child.name for child in p.children]}")
            print(f"Spouse: {p.spouse.name if p.spouse else 'None'}")
        
        elif choice in ["6", "7", "8", "9", "10", "11", "12"]:
            rules = ["inheritance", "authority", "closeness", "age_respect", 
                    "gender_respect", "generation_gap", "family_priority"]
            rule_name = rules[int(choice) - 6]
            
            person1 = get_person_by_number_or_name(family)
            person2 = get_person_by_number_or_name(family)
            result = family.apply_rule(rule_name, person1, person2)
            print(f"\n{rule_name.title()} Rule: {person1} -> {person2} = {result}")
        
        elif choice == "13":
            print("\nRelationship Scores:")
            for name in sorted(family.people.keys()):
                if name != "Abebech":
                    score = family.get_score(name, "Abebech")
                    print(f"{name:12} -> Abebech: {score:2d} points")
        
        elif choice == "14":
            scores = [(name, family.get_score(name, "Abebech")) 
                     for name in family.people.keys() if name != "Abebech"]
            top_5 = sorted(scores, key=lambda x: x[1], reverse=True)[:5]
            print("\nHighest Scoring Relationships:")
            for name, score in top_5:
                print(f"{name:12}: {score} points")
        
        elif choice == "20":
            total = sum(family.get_score(name, "Abebech") 
                       for name in family.people.keys() if name != "Abebech")
            print(f"\nTotal Family Score: {total} points")
            print(f"Average Score: {total / (len(family.people) - 1):.1f} points")
        
        elif choice == "24":
            print("Goodbye!")
            break
        
        else:
            print("Feature coming soon or invalid choice!")

if __name__ == "__main__":
    main()