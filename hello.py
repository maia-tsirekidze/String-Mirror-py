import re
def is_mirror(str1, str2):
    clean1 = re.sub(r'[^a-zA-Z]', '', str1)
    clean2 = re.sub(r'[^a-zA-Z]','',str2)
    return clean1 == clean2[::-1]
    
print(is_mirror("Hello World", "dlroW olleH"))