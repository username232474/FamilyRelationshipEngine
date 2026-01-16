class AdvancedRelationshipEngine:
    def __init__(self):
        self.family_tree = {}
        self.relationship_scores = {
            "Self": 100,
            "Spouse": 95,
            "Parent": 90,
            "Child": 90,
            "Sibling": 85,
            "Grandparent": 80,
            "Grandchild": 80,
            "Great-Grandparent": 75,
            "Great-Grandchild": 75,
            "Uncle/Aunt": 70,
            "Nephew/Niece": 70,
            "Cousin": 60,
            "Second Cousin": 45,
            "Brother-in-law/Sister-in-law": 55,
            "Mother-in-law/Father-in-law": 65,
            "Son-in-law/Daughter-in-law": 65,
            "Step-parent": 60,
            "Step-child": 60,
            "Half-sibling": 70,
            "Godparent": 40,
            "Godchild": 40,
            "Distant relative": 20,
            "Unknown": 0
        }

    def add_family_member(self, name, parents=None, spouse=None, children=None,
                          step_parents=None, godparents=None, godchildren=None):
        self.family_tree[name] = {
            'parents': parents or [],
            'spouse': spouse,
            'children': children or [],
            'step_parents': step_parents or [],
            'godparents': godparents or [],
            'godchildren': godchildren or []
        }

    def find_relationship(self, person1, person2):
        if person1 == person2:
            return "Self", self.relationship_scores["Self"]

        p1_data = self.family_tree.get(person1, {})
        p2_data = self.family_tree.get(person2, {})

        # Spouse
        if p1_data.get('spouse') == person2:
            return "Spouse", self.relationship_scores["Spouse"]

        # Parent/Child
        if person2 in p1_data.get('children', []):
            return "Child", self.relationship_scores["Child"]
        if person2 in p1_data.get('parents', []):
            return "Parent", self.relationship_scores["Parent"]

        # Step relationships
        if person2 in p1_data.get('step_parents', []):
            return "Step-parent", self.relationship_scores["Step-parent"]
        if person1 in p2_data.get('step_parents', []):
            return "Step-child", self.relationship_scores["Step-child"]

        # Godparent relationships
        if person2 in p1_data.get('godparents', []):
            return "Godparent", self.relationship_scores["Godparent"]
        if person2 in p1_data.get('godchildren', []):
            return "Godchild", self.relationship_scores["Godchild"]

        # In-laws
        in_law = self._check_in_laws(person1, person2)
        if in_law:
            return in_law, self.relationship_scores.get(in_law, 50)

        # Siblings (full and half)
        sibling_type = self._check_siblings(person1, person2)
        if sibling_type:
            return sibling_type, self.relationship_scores[sibling_type]

        # Grandparent/Grandchild
        if self._is_grandparent(person1, person2):
            return "Grandchild", self.relationship_scores["Grandchild"]
        if self._is_grandparent(person2, person1):
            return "Grandparent", self.relationship_scores["Grandparent"]

        # Great-Grandparent/Great-Grandchild
        if self._is_great_grandparent(person1, person2):
            return "Great-Grandchild", self.relationship_scores["Great-Grandchild"]
        if self._is_great_grandparent(person2, person1):
            return "Great-Grandparent", self.relationship_scores["Great-Grandparent"]

        # Uncle/Aunt - Nephew/Niece
        if self._is_uncle_aunt(person1, person2):
            return "Nephew/Niece", self.relationship_scores["Nephew/Niece"]
        if self._is_uncle_aunt(person2, person1):
            return "Uncle/Aunt", self.relationship_scores["Uncle/Aunt"]

        # Cousins
        cousin_type = self._check_cousins(person1, person2)
        if cousin_type:
            return cousin_type, self.relationship_scores[cousin_type]

        return "Unknown", self.relationship_scores["Unknown"]

    def _check_siblings(self, person1, person2):
        p1_parents = set(self.family_tree.get(person1, {}).get('parents', []))
        p2_parents = set(self.family_tree.get(person2, {}).get('parents', []))

        if p1_parents == p2_parents and p1_parents:
            return "Sibling"
        elif len(p1_parents & p2_parents) > 0:
            return "Half-sibling"
        return None

    def _check_in_laws(self, person1, person2):
        p1_data = self.family_tree.get(person1, {})
        p2_data = self.family_tree.get(person2, {})

        # Spouse's parents
        if p1_data.get('spouse') and person2 in self.family_tree.get(p1_data['spouse'], {}).get('parents', []):
            return "Mother-in-law/Father-in-law"

        # Child's spouse
        if person2 in p1_data.get('children', []) and self.family_tree.get(person2, {}).get('spouse'):
            return "Son-in-law/Daughter-in-law"

        # Spouse's siblings
        if p1_data.get('spouse'):
            spouse_parents = self.family_tree.get(p1_data['spouse'], {}).get('parents', [])
            for parent in spouse_parents:
                if person2 in self.family_tree.get(parent, {}).get('children', []):
                    return "Brother-in-law/Sister-in-law"

        return None

    def _is_grandparent(self, grandparent, grandchild):
        grandchild_parents = self.family_tree.get(grandchild, {}).get('parents', [])
        return any(parent in self.family_tree.get(grandparent, {}).get('children', [])
                   for parent in grandchild_parents)

    def _is_great_grandparent(self, great_grandparent, great_grandchild):
        great_grandchild_parents = self.family_tree.get(great_grandchild, {}).get('parents', [])
        for parent in great_grandchild_parents:
            if self._is_grandparent(great_grandparent, parent):
                return True
        return False

    def _is_uncle_aunt(self, uncle_aunt, nephew_niece):
        nephew_parents = self.family_tree.get(nephew_niece, {}).get('parents', [])
        for parent in nephew_parents:
            if self._check_siblings(uncle_aunt, parent):
                return True
        return False

    def _check_cousins(self, person1, person2):
        p1_parents = self.family_tree.get(person1, {}).get('parents', [])
        p2_parents = self.family_tree.get(person2, {}).get('parents', [])

        # First cousins
        for p1_parent in p1_parents:
            for p2_parent in p2_parents:
                if self._check_siblings(p1_parent, p2_parent):
                    return "Cousin"

        # Second cousins (grandparents are siblings)
        for p1_parent in p1_parents:
            p1_grandparents = self.family_tree.get(p1_parent, {}).get('parents', [])
            for p2_parent in p2_parents:
                p2_grandparents = self.family_tree.get(p2_parent, {}).get('parents', [])
                for p1_gp in p1_grandparents:
                    for p2_gp in p2_grandparents:
                        if self._check_siblings(p1_gp, p2_gp):
                            return "Second Cousin"

        return None


def setup_extended_family():
    engine = AdvancedRelationshipEngine()

    # Great-Grandparents
    engine.add_family_member("Great-Grandmother", children=["Grandmother"])
    engine.add_family_member("Great-Grandfather", spouse="Great-Grandmother", children=["Grandmother"])

    # Grandparents
    engine.add_family_member("Grandmother", parents=["Great-Grandmother", "Great-Grandfather"],
                             spouse="Grandfather", children=["Mother", "Uncle", "Aunt"])
    engine.add_family_member("Grandfather", spouse="Grandmother", children=["Mother", "Uncle", "Aunt"])

    # Parents and their siblings
    engine.add_family_member("Mother", parents=["Grandmother", "Grandfather"],
                             spouse="Father", children=["You", "Sister", "Brother"])
    engine.add_family_member("Father", spouse="Mother", children=["You", "Sister", "Brother"])
    engine.add_family_member("Uncle", parents=["Grandmother", "Grandfather"],
                             spouse="Aunt-in-law", children=["Cousin1", "Cousin2"])
    engine.add_family_member("Aunt", parents=["Grandmother", "Grandfather"],
                             children=["Cousin3"])
    engine.add_family_member("Aunt-in-law", spouse="Uncle", children=["Cousin1", "Cousin2"])

    # Your generation
    engine.add_family_member("You", parents=["Mother", "Father"], spouse="Your-Spouse")
    engine.add_family_member("Sister", parents=["Mother", "Father"], spouse="Brother-in-law")
    engine.add_family_member("Brother", parents=["Mother", "Father"])
    engine.add_family_member("Your-Spouse", spouse="You")
    engine.add_family_member("Brother-in-law", spouse="Sister")

    # Cousins
    engine.add_family_member("Cousin1", parents=["Uncle", "Aunt-in-law"])
    engine.add_family_member("Cousin2", parents=["Uncle", "Aunt-in-law"])
    engine.add_family_member("Cousin3", parents=["Aunt"])

    # Step and God relationships
    engine.add_family_member("Step-Father", step_parents=["You"])
    engine.add_family_member("Godfather", godchildren=["You"])

    return engine


def main():
    engine = setup_extended_family()

    print("=== EXTENDED FAMILY RELATIONSHIP ENGINE ===\n")

    test_relationships = [
        ("You", "Great-Grandmother"),
        ("You", "Grandmother"),
        ("You", "Mother"),
        ("You", "Sister"),
        ("You", "Brother"),
        ("You", "Uncle"),
        ("You", "Aunt"),
        ("You", "Cousin1"),
        ("You", "Cousin2"),
        ("You", "Your-Spouse"),
        ("You", "Brother-in-law"),
        ("You", "Step-Father"),
        ("You", "Godfather"),
        ("Sister", "Cousin1"),
        ("Cousin1", "Cousin3")
    ]

    total_score = 0
    print("RELATIONSHIP ANALYSIS:")
    print("-" * 50)

    for person1, person2 in test_relationships:
        relationship, score = engine.find_relationship(person1, person2)
        print(f"{person1:15} -> {person2:15}: {relationship:20} ({score:2d} pts)")
        total_score += score

    print("-" * 50)
    print(f"Total Family Score: {total_score} points")
    print(f"Average Strength: {total_score / len(test_relationships):.1f} points")

    # Top scoring relationships
    print(f"\nStrongest Relationships:")
    sorted_scores = sorted(engine.relationship_scores.items(), key=lambda x: x[1], reverse=True)[:5]
    for rel, score in sorted_scores:
        print(f"  {rel}: {score} points")


if __name__ == "__main__":
    main()
