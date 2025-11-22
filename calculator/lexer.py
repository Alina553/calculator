"""
Лексер — это отдельный компонент, который:
 - читает строку посимвольно,
 - объединяет цифры в числа,
 - продуцирует поток токенов.
"""

def collect_numbers(text: str, pos: int) -> tuple[dict, int]:
    number = ''
    while pos < len(text):
        char = text[pos]
        if char.isdigit():
            number += text[pos]
            pos += 1
        else:
            break

        value = int(number)
        token = {"type": "NUMBER", "value": value}

    return token, pos

def collect_operators(text: str, pos: int) -> tuple[dict, int]:

    char = text[pos]

    if char == '+':
        return  {"type": "PLUS", "value": char}, pos + 1
    elif char == '-':
        return  {"type": "MINUS", "value": char}, pos + 1
    if char == '(':
        return  {"type": "LEFT_PARENT", "value": char}, pos + 1
    if char == ')':
        return  {"type": "RIGHT_PARENT", "value": char}, pos + 1
    if char == '*':
        return  {"type": "MUL", "value": char}, pos + 1
    if char == '/':
        return  {"type": "DIV", "value": char}, pos + 1
    if char == '^':
        return  {"type": "POW", "value": char}, pos + 1
    if char == '+':
        return  {"type": "NUMBER", "value": char}, pos + 1
    else:
        raise ValueError(f"Operator {char} not supported")



def tokenize(text: str):
    tokens = []
    pos = 0

    while pos < len(text):
        if text[pos].isdigit():
            token, pos_new = collect_numbers(text, pos)
            tokens.append(token)
            pos = pos_new
        elif text[pos] == ' ':
            pos += 1
        elif not text[pos].isdigit():
            token, pos_new = collect_operators(text, pos)
            tokens.append(token)
            pos = pos_new

    return tokens

ex = tokenize("123+2 - 1")
print(ex)


