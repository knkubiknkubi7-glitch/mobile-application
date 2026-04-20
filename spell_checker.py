"""
Spell Checker and Text Corrector
Fixes common spelling mistakes in AI-generated responses
"""

import re
from typing import Dict

class SpellChecker:
    """Fix common spelling mistakes in text"""
    
    def __init__(self):
        # Common spelling corrections
        self.corrections = {
            # Common mistakes
            'recieve': 'receive',
            'occured': 'occurred',
            'occuring': 'occurring',
            'seperate': 'separate',
            'definately': 'definitely',
            'acheive': 'achieve',
            'acheiving': 'achieving',
            'beleive': 'believe',
            'occassion': 'occasion',
            'occassional': 'occasional',
            'untill': 'until',
            'sucessful': 'successful',
            'suceed': 'succeed',
            'suceeded': 'succeeded',
            'experiance': 'experience',
            'sciense': 'science',
            'technolgy': 'technology',
            'goverment': 'government',
            'enviroment': 'environment',
            'developement': 'development',
            'begining': 'beginning',
            'occurance': 'occurrence',
            'recomend': 'recommend',
            'comittee': 'committee',
            'accomodate': 'accommodate',
            'embarass': 'embarrass',
            'concious': 'conscious',
            'millenium': 'millennium',
            'independant': 'independent',
            'refered': 'referred',
            'prefered': 'preferred',
            'writting': 'writing',
            'occassionally': 'occasionally',
            'maintainance': 'maintenance',
            'apparant': 'apparent',
            'arguement': 'argument',
            'collegue': 'colleague',
            'concensus': 'consensus',
            'liason': 'liaison',
            'persue': 'pursue',
            'existance': 'existence',
            'persistant': 'persistent',
            'dependant': 'dependent',
            'calender': 'calendar',
            'harrass': 'harass',
            'neccessary': 'necessary',
            'pronounciation': 'pronunciation',
            'publically': 'publicly',
            'wich': 'which',
            'thier': 'their',
            'reccommend': 'recommend',
            'tommorrow': 'tomorrow',
            'wierd': 'weird',
            'foriegn': 'foreign',
            'nieghbor': 'neighbor',
            'breif': 'brief',
            'cheif': 'chief',
            'peice': 'piece',
            'feild': 'field',
            'yeild': 'yield',
            'wierd': 'weird',
            'heighth': 'height',
            'fourty': 'forty',
            'ninty': 'ninety',
            'enviromental': 'environmental',
            'responsability': 'responsibility',
            'relavent': 'relevant',
            'similiar': 'similar',
            'suprise': 'surprise',
            'theif': 'thief',
            'alot': 'a lot',
            'basicly': 'basically',
            'finaly': 'finally',
            'actualy': 'actually',
            'occassionaly': 'occasionally',
            'especialy': 'especially',
            'realy': 'really',
            'usualy': 'usually',
            'generaly': 'generally',
            'naturaly': 'naturally',
            'personaly': 'personally',
            'practicaly': 'practically',
            'technicaly': 'technically',
            'criticaly': 'critically',
            'physicaly': 'physically',
            'mentaly': 'mentally',
            'emotionaly': 'emotionally',
            'traditionaly': 'traditionally',
            'historicaly': 'historically',
            'politicaly': 'politically',
            'economicaly': 'economically',
            'specificaly': 'specifically',
            'artifical': 'artificial',
            'inteligence': 'intelligence',
            'analize': 'analyze',
            'analizing': 'analyzing',
            'develope': 'develop',
            'competetive': 'competitive',
            'sucessfully': 'successfully',
        }
        
    def fix_spelling(self, text: str) -> str:
        """Fix spelling mistakes in text"""
        if not text:
            return text
            
        corrected_text = text
        
        # Fix each spelling mistake
        for mistake, correction in self.corrections.items():
            # Replace with word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(mistake) + r'\b'
            corrected_text = re.sub(pattern, correction, corrected_text, flags=re.IGNORECASE)
            
            # Handle capitalized versions
            if mistake[0].islower():
                capitalized_mistake = mistake.capitalize()
                capitalized_correction = correction.capitalize()
                pattern = r'\b' + re.escape(capitalized_mistake) + r'\b'
                corrected_text = re.sub(pattern, capitalized_correction, corrected_text)
        
        return corrected_text
    
    def clean_text(self, text: str) -> str:
        """Clean and improve text quality"""
        if not text:
            return text
            
        # Fix spelling
        text = self.fix_spelling(text)
        
        # Fix common grammar issues
        text = re.sub(r'\s+', ' ', text)  # Multiple spaces
        text = re.sub(r'\n\s*\n\s*\n+', '\n\n', text)  # Multiple newlines
        text = text.strip()
        
        return text
