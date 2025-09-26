class QueryTranslator:
    def __init__(self):
        self.condition_keywords = {
            'above': '>',
            'greater': '>',
            'more': '>',
            'over': '>',
            'below': '<',
            'less': '<',
            'under': '<',
            'equal': '=',
            'equals': '=',
            'exactly': '='
        }
        
        self.target_tables = {
            'students': 'students',
            'student': 'students',
            'marks': 'student_grades',
            'grades': 'student_grades',
            'scores': 'student_scores'
        }
    
    def extract_numerical_value(self, text):
        """Extract numbers from text using different methods"""
        words = text.split()
        
        # Method 1: Direct number detection
        for word in words:
            if word.isdigit():
                return int(word)
        
        # Method 2: Number words mapping (basic)
        number_words = {
            'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5,
            'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10
        }
        
        for word in words:
            if word in number_words:
                return number_words[word]
        
        return None
    
    def identify_comparison_operator(self, text):
        """Identify comparison operator from natural language"""
        words = text
