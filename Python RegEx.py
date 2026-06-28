# Python RegEx  
# Regular expressions (RegEx) are a powerful tool for searching and manipulating strings based on specific patterns. In Python, you can use the built-in re module to work with regular expressions. Here are some common RegEx functions and examples:
import re   
# 1. re.match(): Checks for a match only at the beginning of the string.

text = "Hello, World!"
match = re.match(r'Hello', text)
if match:
    print("Match found:", match.group())  # Output: Match found: Hello
    
# 2. re.search(): Searches for a match anywhere in the string.

search = re.search(r'World', text)
if search:
    print("Search found:", search.group())  # Output: Search found: World   
    
# 3. re.findall(): Returns a list of all non-overlapping matches in the string.

findall = re.findall(r'\w+', text)
print("Findall found:", findall)  # Output: Findall found: ['Hello', 'World']

# 4. re.sub(): Replaces occurrences of a pattern with a specified replacement string.

sub = re.sub(r'World', 'Python', text)
print("Substitution result:", sub)  # Output: Substitution result: Hello, Python

# 5. re.split(): Splits the string by the occurrences of a pattern.

split = re.split(r',\s*', text)
print("Split result:", split)  # Output: Split result: ['Hello', 'World!']

# 6. re.compile(): Compiles a regular expression pattern into a regular expression object, which can be used for matching.

pattern = re.compile(r'\w+')
matches = pattern.findall(text)
print("Compiled pattern matches:", matches)  # Output: Compiled pattern matches: ['Hello', 'World']

# These are just a few examples of how to use regular expressions in Python. Regular expressions can be quite complex, and there are many more functions and features available in the re module. You can refer to the official Python documentation for more information on regular expressions and the re module.
