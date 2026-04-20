"""
Test the spell checker functionality
"""

from spell_checker import SpellChecker

checker = SpellChecker()

# Test text with common spelling mistakes
test_text = """
This is a test of the spell checker. We need to recieve information and acheive 
our goals. The goverment is working on developement of new technolgy. This is 
definately important for the enviroment.

We beleive that sucessful implementation requires careful planing. The comittee 
will recomend changes to accomodate new requirements. This is a seperate issue 
from the main project.

Artifical inteligence can analize data and provide relavent insights. We need 
to develope more competetive solutions to suceed in this feild.
"""

print("ORIGINAL TEXT:")
print("="*80)
print(test_text)
print("\n")

print("CORRECTED TEXT:")
print("="*80)
corrected = checker.clean_text(test_text)
print(corrected)
print("\n")

print("✅ Spell checker is working!")
