import json
import re
from typing import Dict, List, Tuple
from dataclasses import dataclass
from difflib import SequenceMatcher

@dataclass
class NECReference:
    article: str
    section: str
    title: str
    description: str
    keywords: List[str]

class NECCodeLookup:
    def __init__(self):
        self.code_database = self._initialize_sample_database()

    def _initialize_sample_database(self) -> List[NECReference]:
        """Initialize with sample NEC references (in practice, load from comprehensive database)"""
        return [
            NECReference(
                article="210",
                section="210.19",
                title="Conductors — Minimum Ampacity and Size",
                description="Branch-circuit conductors shall have an ampacity not less than the maximum load to be served",
                keywords=["conductor", "ampacity", "branch circuit", "wire size", "current", "load"]
            ),
            NECReference(
                article="250",
                section="250.4",
                title="General Requirements for Grounding and Bonding",
                description="Grounding of electrical systems, circuit conductors, surge arresters, and conductive materials",
                keywords=["grounding", "bonding", "ground", "earth", "safety", "fault"]
            ),
            NECReference(
                article="310",
                section="310.15",
                title="Ampacities for Conductors Rated 0-2000 Volts",
                description="Tables for conductor ampacities based on temperature rating and installation method",
                keywords=["ampacity", "conductor", "temperature", "rating", "wire", "current capacity"]
            ),
            NECReference(
                article="430",
                section="430.52",
                title="Rating or Setting for Individual Motor Circuit",
                description="Motor branch-circuit short-circuit and ground-fault protective devices",
                keywords=["motor", "protection", "circuit breaker", "fuse", "overload", "short circuit"]
            ),
            NECReference(
                article="240",
                section="240.4",
                title="Protection of Conductors",
                description="Conductors shall be protected against overcurrent in accordance with their ampacities",
                keywords=["overcurrent", "protection", "fuse", "circuit breaker", "conductor protection"]
            ),
            NECReference(
                article="110",
                section="110.14",
                title="Electrical Connections",
                description="Electrical connections shall be made with listed connectors or by brazing, welding, or soldering",
                keywords=["connections", "terminals", "splicing", "wire nuts", "connectors"]
            ),
        ]

    def search_by_keywords(self, query: str, min_score: float = 0.3) -> List[Tuple[NECReference, float]]:
        """Search NEC references by keywords with relevance scoring"""
        query_words = self._extract_keywords(query.lower())
        results = []

        for ref in self.code_database:
            score = self._calculate_relevance_score(query_words, ref)
            if score >= min_score:
                results.append((ref, score))

        # Sort by relevance score (highest first)
        results.sort(key=lambda x: x[1], reverse=True)
        return results

    def _extract_keywords(self, text: str) -> List[str]:
        """Extract meaningful keywords from search text"""
        # Remove common stop words and extract meaningful terms
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were'}
        words = re.findall(r'\b\w+\b', text.lower())
        return [word for word in words if word not in stop_words and len(word) > 2]

    def _calculate_relevance_score(self, query_words: List[str], ref: NECReference) -> float:
        """Calculate relevance score between query and NEC reference"""
        if not query_words:
            return 0.0

        # Combine all searchable text from the reference
        searchable_text = ' '.join([
            ref.title.lower(),
            ref.description.lower(),
            ' '.join(ref.keywords)
        ])

        total_score = 0.0
        matched_words = 0

        for query_word in query_words:
            best_match_score = 0.0

            # Check exact matches in keywords (highest weight)
            if query_word in ref.keywords:
                best_match_score = 1.0
            else:
                # Check fuzzy matches in all text
                for ref_word in searchable_text.split():
                    similarity = SequenceMatcher(None, query_word, ref_word).ratio()
                    if similarity > best_match_score:
                        best_match_score = similarity

            if best_match_score > 0.6:  # Threshold for considering a match
                total_score += best_match_score
                matched_words += 1

        # Return average score weighted by match percentage
        if matched_words == 0:
            return 0.0

        match_percentage = matched_words / len(query_words)
        return (total_score / matched_words) * match_percentage

    def search_by_article(self, article_number: str) -> List[NECReference]:
        """Search by specific article number"""
        return [ref for ref in self.code_database if ref.article == article_number]

    def display_results(self, results: List[Tuple[NECReference, float]]):
        """Display search results in a formatted way"""
        if not results:
            print("No matching NEC references found.")
            return

        print(f"\nFound {len(results)} matching NEC reference(s):\n")
        print("-" * 80)

        for i, (ref, score) in enumerate(results, 1):
            print(f"{i}. Article {ref.article}, Section {ref.section}")
            print(f"   Title: {ref.title}")
            print(f"   Description: {ref.description}")
            print(f"   Keywords: {', '.join(ref.keywords)}")
            print(f"   Relevance Score: {score:.2f}")
            print("-" * 80)

def main():
    """Main program loop for interactive NEC code lookup"""
    lookup = NECCodeLookup()

    print("NEC Electrical Code Keyword Lookup Tool")
    print("=" * 50)
    print("Enter keywords to search for relevant NEC codes")
    print("Type 'quit' to exit, 'help' for commands")

    while True:
        try:
            user_input = input("\nEnter search terms: ").strip()

            if user_input.lower() == 'quit':
                print("Goodbye!")
                break
            elif user_input.lower() == 'help':
                print("\nAvailable commands:")
                print("- Enter keywords (e.g., 'motor protection', 'grounding', 'conductor ampacity')")
                print("- 'article XXX' to search by article number")
                print("- 'quit' to exit")
                continue
            elif user_input.lower().startswith('article '):
                article_num = user_input.split()[1]
                results = lookup.search_by_article(article_num)
                formatted_results = [(ref, 1.0) for ref in results]  # Perfect score for exact article match
                lookup.display_results(formatted_results)
            elif user_input:
                results = lookup.search_by_keywords(user_input)
                lookup.display_results(results)
            else:
                print("Please enter search terms or a command.")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

# Enhanced version with external data integration
class EnhancedNECLookup(NECCodeLookup):
    """Enhanced version that can integrate with external NEC data sources"""

    def load_from_json(self, filename: str):
        """Load NEC references from JSON file"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                self.code_database = [
                    NECReference(**item) for item in data
                ]
            print(f"Loaded {len(self.code_database)} NEC references from {filename}")
        except FileNotFoundError:
            print(f"File {filename} not found. Using sample database.")
        except Exception as e:
            print(f"Error loading data: {e}")

    def export_to_json(self, filename: str):
        """Export current database to JSON file"""
        try:
            data = [
                {
                    'article': ref.article,
                    'section': ref.section,
                    'title': ref.title,
                    'description': ref.description,
                    'keywords': ref.keywords
                }
                for ref in self.code_database
            ]
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2)
            print(f"Exported {len(data)} references to {filename}")
        except Exception as e:
            print(f"Error exporting data: {e}")

    def add_reference(self, article: str, section: str, title: str,
                     description: str, keywords: List[str]):
        """Add a new NEC reference to the database"""
        new_ref = NECReference(article, section, title, description, keywords)
        self.code_database.append(new_ref)
        print(f"Added reference for Article {article}, Section {section}")

# Example usage and data file creation
def create_sample_data_file():
    """Create a sample JSON data file for testing"""
    sample_data = [
        {
            "article": "220",
            "section": "220.12",
            "title": "Lighting Load for Listed Occupancies",
            "description": "General lighting loads by occupancy type",
            "keywords": ["lighting", "load", "calculation", "occupancy", "watts", "square foot"]
        },
        {
            "article": "334",
            "section": "334.80",
            "title": "Ampacity of Type NM Cable",
            "description": "Ampacity ratings for nonmetallic-sheathed cable",
            "keywords": ["NM cable", "romex", "ampacity", "nonmetallic", "residential", "wiring"]
        }
    ]

    with open('nec_sample_data.json', 'w') as f:
        json.dump(sample_data, f, indent=2)
    print("Created nec_sample_data.json")

if __name__ == "__main__":
    # Uncomment to create sample data file
    # create_sample_data_file()

    # Run the main program
    main()
