import re
from dataclasses import dataclass

@dataclass
class Token:
    type: str
    value: str



def tokenize(text_code):

    token_patterns = [
        ("PRINT", r"print"),
        ("LPAREN", r"\("),
        ("RPAREN", r"\)"),
        ("SEMICOLON", r";"),
        ("NUMBER", r"\d+"),
    ]

    tokens = []

    
    while text_code:

       
        text_code = text_code.lstrip()

        matched = False

        
        for token_type, pattern in token_patterns:

            match = re.match(pattern, text_code)

            if match:

               
                value = match.group(0)

                
                token = Token(token_type, value)

                
                tokens.append(token)

               

                matched = True
                break

        
        if not matched:
            raise ValueError(f"Unexpected character: {text_code[0]}")

    return tokens



text_code = "print(42);"


tokens = tokenize(text_code)


for token in tokens:
    print(token)