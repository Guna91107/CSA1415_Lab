class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if not self.items:
            raise Exception("Stack Underflow")
        return self.items.pop()

    def display(self):
        print("Stack :", self.items)


def evaluate_postfix(expression):

    stack = Stack()
    tokens = expression.split()

    print("\nPostfix Evaluation")
    print("-" * 65)

    for token in tokens:

        if token.lstrip('-').isdigit():

            print(f"\nRead Operand : {token}")

            stack.push(int(token))

            print(f"Action : Push {token}")
            stack.display()

        elif token in ['+', '-', '*', '/']:

            print(f"\nRead Operator : {token}")

            if len(stack.items) < 2:
                raise Exception("Invalid Postfix Expression")

            operand2 = stack.pop()
            operand1 = stack.pop()

            print(f"Pop Operand 2 : {operand2}")
            print(f"Pop Operand 1 : {operand1}")

            if token == '+':
                result = operand1 + operand2

            elif token == '-':
                result = operand1 - operand2

            elif token == '*':
                result = operand1 * operand2

            else:
                result = operand1 / operand2

            print("\nIntermediate Computation")
            print(f"{operand1} {token} {operand2} = {result}")

            stack.push(result)

            print(f"\nAction : Push {result}")
            stack.display()

        else:
            raise Exception(f"Invalid Symbol : {token}")

        print("-" * 65)

    if len(stack.items) != 1:
        raise Exception("Invalid Postfix Expression")

    return stack.pop()


def main():

    print("=" * 65)
    print("             POSTFIX EXPRESSION EVALUATION")
    print("=" * 65)

    print("\nInstructions")
    print("------------")
    print("Enter postfix expression with spaces.")

    expression = input("\nEnter Postfix Expression : ")

    try:

        result = evaluate_postfix(expression)

        print("\n" + "=" * 65)
        print(f"Final Evaluated Result : {result}")
        print("=" * 65)

        print("\nRelation to S-Attributed Definitions")
        print("------------------------------------")
        print("1. Operands are pushed onto the stack.")
        print("2. Each operator waits until both operands are available.")
        print("3. Intermediate results are synthesized from operand values.")
        print("4. The synthesized result is pushed back onto the stack.")
        print("5. Evaluation proceeds in a Bottom-Up manner.")

    except Exception as e:
        print("\nError :", e)


if __name__ == "__main__":
    main()