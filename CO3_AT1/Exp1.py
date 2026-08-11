from graphviz import Digraph


class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
        self.attr = None


class Tokenizer:
    def __init__(self, expression):
        self.tokens = []
        self.pos = 0
        self.tokenize(expression)

    def tokenize(self, expression):
        i = 0

        while i < len(expression):

            if expression[i].isspace():
                i += 1
                continue

            if expression[i].isdigit():
                num = ""

                while i < len(expression) and expression[i].isdigit():
                    num += expression[i]
                    i += 1

                self.tokens.append(num)
                continue

            if expression[i] in "+-*/()":
                self.tokens.append(expression[i])

            else:
                raise Exception(f"Invalid Character '{expression[i]}'")

            i += 1

        self.tokens.append("EOF")

    def current(self):
        return self.tokens[self.pos]

    def consume(self):
        self.pos += 1


class Parser:

    def __init__(self, tokenizer):
        self.tk = tokenizer

    def expression(self):

        node = self.term()

        while self.tk.current() in ['+', '-']:
            op = self.tk.current()
            self.tk.consume()
            node = Node(op, node, self.term())

        return node

    def term(self):

        node = self.factor()

        while self.tk.current() in ['*', '/']:
            op = self.tk.current()
            self.tk.consume()
            node = Node(op, node, self.factor())

        return node

    def factor(self):

        token = self.tk.current()

        if token.isdigit():
            self.tk.consume()
            return Node(int(token))

        if token == '(':
            self.tk.consume()

            node = self.expression()

            if self.tk.current() != ')':
                raise Exception("Missing ')'")

            self.tk.consume()
            return node

        raise Exception("Invalid Expression")


def evaluate(node):

    if node.left is None and node.right is None:
        node.attr = node.value
        print(f"\nLeaf Node : {node.value}")
        print(f"Synthesized Attribute = {node.attr}")
        return node.attr

    left = evaluate(node.left)
    right = evaluate(node.right)

    print(f"\nEvaluating Operator '{node.value}'")
    print(f"Left Synthesized Attribute  = {left}")
    print(f"Right Synthesized Attribute = {right}")

    if node.value == '+':
        node.attr = left + right

    elif node.value == '-':
        node.attr = left - right

    elif node.value == '*':
        node.attr = left * right

    elif node.value == '/':
        node.attr = left / right

    print(f"Synthesized Attribute = {node.attr}")

    return node.attr
def draw_syntax_tree(root):

    dot = Digraph("SyntaxTree", format="png")

    dot.attr(rankdir="TB")
    dot.attr(nodesep="0.7")
    dot.attr(ranksep="0.8")
    dot.attr(splines="true")

    count = 0

    def add(node):

        nonlocal count

        if node is None:
            return None

        node_id = f"N{count}"
        count += 1

        if isinstance(node.value, int):
            color = "palegreen"
        else:
            color = "lightskyblue"

        label = f"{node.value}\nValue = {node.attr}"

        dot.node(
            node_id,
            label=label,
            shape="circle",
            style="filled",
            fillcolor=color,
            fontsize="14"
        )

        if node.left:
            left_id = add(node.left)
            dot.edge(node_id, left_id)

        if node.right:
            right_id = add(node.right)
            dot.edge(node_id, right_id)

        return node_id

    add(root)

    dot.render("Annotated_Syntax_Tree", view=True)

    print("\nAnnotated Syntax Tree generated successfully.")
    print("Image File : Annotated_Syntax_Tree.png")


def main():

    print("=" * 65)
    print("      SYNTAX DIRECTED DEFINITION (SDD) DEMONSTRATION")
    print("=" * 65)

    print("\nGrammar Used")
    print("-------------")
    print("E → T {( + | - ) T}")
    print("T → F {( * | / ) F}")
    print("F → number | (E)")

    expression = input("\nEnter Arithmetic Expression : ")

    try:

        tokenizer = Tokenizer(expression)
        parser = Parser(tokenizer)

        tree = parser.expression()

        if tokenizer.current() != "EOF":
            raise Exception("Invalid Expression")

        print("\nBottom-Up Evaluation")
        print("-" * 55)

        result = evaluate(tree)

        print("\nFinal Computed Value :", result)

        draw_syntax_tree(tree)

    except Exception as e:
        print("\nError :", e)


if __name__ == "__main__":
    main()