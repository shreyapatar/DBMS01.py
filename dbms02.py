import re
from typing import List, Dict, Optional

class AdvancedQueryProcessor:
    def __init__(self):
        self.field_identifiers = {
            'marks': ['marks', 'score', 'grades?', 'results?'],
            'age': ['age', 'aged?', 'years? old'],
            'grade': ['grade', 'level', 'class'],
            'name': ['name', 'student name', 'called']
        }
        
        self.comparison_terms = {
            'greater': ['above', 'over', 'greater than', 'more than', 'higher than'],
            'lesser': ['below', 'under', 'less than', 'lower than', 'younger than'],
            'equal': ['equal to', 'exactly', 'of', 'at', 'is']
        }
        
        self.logical_operators = {
            'and': ['and', 'also', 'plus', 'with'],
            'or': ['or', 'either', 'alternatively']
        }

    def extract_numeric_values(self, text: str) -> List[float]:
        """Extract all numeric values from text using multiple methods"""
        numbers = []
        
        # Method 1: Direct digits
        numbers.extend([float(match) for match in re.findall(r'\b\d+\b', text)])
        
        # Method 2: Number words (basic)
        number_words = {
            'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5,
            'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10
        }
        
        for word, value in number_words.items():
            if word in text:
                numbers.append(value)
                
        return numbers

    def identify_field(self, text: str) -> Optional[str]:
        """Identify which database field is being referenced"""
        for field, patterns in self.field_identifiers.items():
            for pattern in patterns:
                if re.search(r'\b' + pattern + r'\b', text):
                    return field
        return None

    def determine_comparison(self, text: str) -> Optional[str]:
        """Determine the comparison operator from natural language"""
        for operator_type, terms in self.comparison_terms.items():
            for term in terms:
                if term in text:
                    return {
                        'greater': '>',
                        'lesser': '<', 
                        'equal': '='
                    }[operator_type]
        return None

    def parse_conditions(self, text: str) -> List[Dict]:
        """Parse multiple conditions from the query"""
        conditions = []
        numbers = self.extract_numeric_values(text)
        
        # Split query by logical operators to find individual conditions
        clauses = re.split(r'\b(?:and|or|with)\b', text, flags=re.IGNORECASE)
        
        for clause in clauses:
            field = self.identify_field(clause)
            operator = self.determine_comparison(clause)
            
            if field and operator and numbers:
                # Assign numbers to conditions sequentially
                condition = {
                    'field': field,
                    'operator': operator,
                    'value': numbers[len(conditions)] if len(conditions) < len(numbers) else numbers[-1]
                }
                conditions.append(condition)
                
        return conditions

    def build_sql_query(self, conditions: List[Dict]) -> str:
        """Construct SQL query from parsed conditions"""
        base_query = "SELECT student_id, name, marks, age, grade FROM students"
        
        if not conditions:
            return base_query + " ORDER BY marks DESC;"
        
        where_clauses = []
        for cond in conditions:
            if cond['field'] == 'grade':
                where_clauses.append(f"{cond['field']} = '{chr(64 + int(cond['value']))}'")
            else:
                where_clauses.append(f"{cond['field']} {cond['operator']} {cond['value']}")
        
        where_clause = " WHERE " + " AND ".join(where_clauses)
        return base_query + where_clause + ";"

    def process_natural_language(self, user_query: str) -> str:
        """Main method to convert natural language to SQL"""
        conditions = self.parse_conditions(user_query.lower())
        return self.build_sql_query(conditions)

def main():
    processor = AdvancedQueryProcessor()
    
    print("🧠 Intelligent Query Translator")
    print("=" * 50)
    print("Supported patterns:")
    print("• Marks above 85")
    print("• Age below 20 and grade A") 
    print("• Students with scores over 90 or age under 18")
    print()
    
    test_queries = [
        "show students with marks above 80",
        "list students older than 20 and with grade A",
        "find students with scores over 90 or age under 18"
    ]
    
    print("Example translations:")
    for query in test_queries:
        result = processor.process_natural_language(query)
        print(f"📝 '{query}'")
        print(f"   → {result}")
    print()
    
    while True:
        user_input = input("\nEnter your query (or 'quit'): ").strip()
        
        if user_input.lower() in ['quit', 'exit', '']:
            print("Thank you for using the query translator! 👋")
            break
            
        try:
            sql_result = processor.process_natural_language(user_input)
            print(f"\n🔍 Input: {user_input}")
            print(f"📊 SQL:   {sql_result}")
            
        except Exception as e:
            print(f"❌ Error processing query: {e}")

if __name__ == "__main__":
    main()
