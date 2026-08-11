from graphviz import Digraph


class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
        self.inherited = ""
        self.synthesized = None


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

            if expression[i].isalnum():
                self.tokens.append(expression[i])

            elif expression[i] in "+-*/()":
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

        if token.isalnum():
            self.tk.consume()
            return Node(token)

        if token == '(':
            self.tk.consume()

            node = self.expression()

            if self.tk.current() != ')':
                raise Exception("Missing ')'")

            self.tk.consume()
            return node

        raise Exception("Invalid Expression")


def assign_inherited(node, parent="Root"):

    if node is None:
        return

    node.inherited = parent

    print(f"Visiting Node : {node.value}")
    print(f"Inherited Attribute : {parent}\n")

    assign_inherited(node.left, node.value)
    assign_inherited(node.right, node.value)


def evaluate(node, symbol_table):

    if node.left is None and node.right is None:

        if str(node.value).isdigit():
            node.synthesized = int(node.value)
        else:
            node.synthesized = symbol_table[node.value]

        print(f"Leaf Node : {node.value}")
        print(f"Synthesized Value = {node.synthesized}\n")

        return node.synthesized

    left = evaluate(node.left, symbol_table)
    right = evaluate(node.right, symbol_table)

    print(f"Evaluating : {left} {node.value} {right}")

    if node.value == '+':
        node.synthesized = left + right

    elif node.value == '-':
        node.synthesized = left - right

    elif node.value == '*':
        node.synthesized = left * right

    elif node.value == '/':
        node.synthesized = left / right

    print(f"Synthesized Value = {node.synthesized}\n")

    return node.synthesized


def draw_tree(root):

    dot = Digraph("LAttributedTree", format="png")

    dot.attr(
        rankdir="TB",
        nodesep="0.9",
        ranksep="1.0",
        splines="polyline"
    )

    dot.attr(
        label="L-Attributed Syntax Tree",
        labelloc="t",
        fontsize="20"
    )

    count = 0

    def add(node):

        nonlocal count

        if node is None:
            return None

        node_id = f"N{count}"
        count += 1

        if node.value in ['+', '-', '*', '/']:
            color = "lightskyblue"
            shape = "circle"
        else:
            color = "palegreen"
            shape = "ellipse"

        label = (
            f"{node.value}\n"
            f"Inh : {node.inherited}\n"
            f"Syn : {node.synthesized}"
        )

        dot.node(
            node_id,
            label=label,
            shape=shape,
            style="filled",
            fillcolor=color,
            fontsize="14"
        )

        if node.left:
            left = add(node.left)
            dot.edge(node_id, left)

        if node.right:
            right = add(node.right)
            dot.edge(node_id, right)

        return node_id

    add(root)

    dot.render("L_Attributed_Tree", view=True)

    print("\nAnnotated Syntax Tree generated successfully.")
    print("Image File : L_Attributed_Tree.png")


def main():

    print("=" * 70)
    print("          L-ATTRIBUTED DEFINITION DEMONSTRATION")
    print("=" * 70)

    print("\nGrammar Used")
    print("------------")
    print("E → T {( + | - ) T}")
    print("T → F {( * | / ) F}")
    print("F → id | number | (E)")

    expression = input("\nEnter Arithmetic Expression : ")

    try:

        tokenizer = Tokenizer(expression)
        parser = Parser(tokenizer)

        tree = parser.expression()

        if tokenizer.current() != "EOF":
            raise Exception("Invalid Expression")

        variables = sorted(set(ch for ch in expression if ch.isalpha()))

        symbol_table = {}

        if variables:

            print("\nEnter Variable Values")

            for var in variables:
                symbol_table[var] = int(input(f"{var} = "))

        print("\nTop-Down Parsing Trace")
        print("-" * 45)

        assign_inherited(tree)

        print("\nExpression Evaluation")
        print("-" * 45)

        result = evaluate(tree, symbol_table)

        print("=" * 45)
        print("Final Computed Value :", result)
        print("=" * 45)

        draw_tree(tree)

    except Exception as e:
        print("\nError :", e)


if __name__ == "__main__":
    main()