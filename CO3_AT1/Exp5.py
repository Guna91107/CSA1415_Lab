class SemanticAnalyzer:

    VALID_TYPES = ["int", "float", "char"]
    VALID_OPERATORS = ["+", "-", "*", "/"]

    def check(self, type1, operator, type2):

        if type1 not in self.VALID_TYPES:
            raise Exception(f"Invalid Data Type : {type1}")

        if type2 not in self.VALID_TYPES:
            raise Exception(f"Invalid Data Type : {type2}")

        if operator not in self.VALID_OPERATORS:
            raise Exception(f"Invalid Operator : {operator}")

        print("\nSemantic Analysis")
        print("-" * 40)

        print(f"Operand 1 Type : {type1}")
        print(f"Operator       : {operator}")
        print(f"Operand 2 Type : {type2}")

        # Invalid use of char in arithmetic
        if type1 == "char" or type2 == "char":

            print("\nResult : Type Error")
            print("Reason : Arithmetic operations involving 'char' are not allowed.")

            return

        # Type promotion
        if type1 == "float" or type2 == "float":

            print("\nResult : Expression is Valid")
            print("Type Promotion : int → float")
            print("Resulting Type : float")

        else:

            print("\nResult : Expression is Valid")
            print("Resulting Type : int")


def main():

    print("=" * 70)
    print("                  TYPE CHECKING")
    print("=" * 70)

    print("\nSupported Data Types")
    print("-" * 30)
    print("int")
    print("float")
    print("char")

    print("\nSupported Operators")
    print("-" * 30)
    print("+   -   *   /")

    type1 = input("\nEnter First Operand Type  : ").strip()
    operator = input("Enter Operator            : ").strip()
    type2 = input("Enter Second Operand Type : ").strip()

    analyzer = SemanticAnalyzer()

    try:

        analyzer.check(type1, operator, type2)

        print("\nCompiler Usage")
        print("-" * 40)
        print("1. Detects type mismatch errors.")
        print("2. Performs type promotion.")
        print("3. Prevents invalid arithmetic operations.")
        print("4. Ensures semantic correctness.")
        print("5. Produces a valid resulting type before code generation.")

    except Exception as e:

        print("\nError :", e)


if __name__ == "__main__":
    main()