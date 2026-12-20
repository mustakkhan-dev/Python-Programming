def infix_to_postfix(expression):
    stack = []
    postfix = ""
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}

    for char in expression:
        if char.isalnum():
            postfix += char

        elif char == '(':
            stack.append(char)

        elif char == ')':
            while stack and stack[-1] != '(':
                postfix += stack.pop()
            if stack:
                stack.pop()

        else:
            while (stack and stack[-1] != '(' and
                   (precedence.get(stack[-1], 0) > precedence.get(char, 0)
                    or (precedence.get(stack[-1], 0) == precedence.get(char, 0)
                        and char != '^'))):
                postfix += stack.pop()
            stack.append(char)

    while stack:
        postfix += stack.pop()

    return postfix


expression = input("Enter infix expression: ")
print("Postfix expression:", infix_to_postfix(expression))
