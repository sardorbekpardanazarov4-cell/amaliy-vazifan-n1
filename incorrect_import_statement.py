def fix_import(s):
    
    parts = s.split()
    
    
    return f"from {parts[3]} import {parts[1]}"



assert fix_import("import object from module_name") == "from module_name import object"
assert fix_import("import randint from random") == "from random import randint"


