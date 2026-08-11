class Type:

    VALID_TYPES = ["int", "float", "char"]

    def __init__(self, type_expression):

        self.original = type_expression.strip()
        self.base_type = ""
        self.pointer_level = 0

        self.parse()

    def parse(self):

        temp = self.original

        while temp.endswith("*"):
            self.pointer_level += 1
            temp = temp[:-1]

        if temp not in self.VALID_TYPES:
            raise Exception("Unsupported Data Type")

        self.base_type = temp

    def display(self):

        print(f"Original Type : {self.original}")
        print(f"Base Type     : {self.base_type}")
        print(f"Pointer Level : {self.pointer_level}")


def check_equivalence(type1, type2):

    print("\nType 1")
    print("-" * 35)
    type1.display()

    print("\nType 2")
    print("-" * 35)
    type2.display()

    print("\nSemantic Analysis")
    print("-" * 35)

    print(f"Comparing Base Types     : {type1.base_type} vs {type2.base_type}")
    print(f"Comparing Pointer Levels : {type1.pointer_level} vs {type2.pointer_level}")

    if (type1.base_type == type2.base_type and
            type1.pointer_level == type2.pointer_level):

        print("\nResult : Types are Equivalent")

    else:

        print("\nResult : Types are NOT Equivalent")

        print("\nReason")
        print("-" * 35)

        if (type1.base_type != type2.base_type and
                type1.pointer_level != type2.pointer_level):

            print("Base types and pointer levels are different.")

        elif type1.base_type != type2.base_type:

            print("Base types are different.")

        else:

            print("Pointer levels are different.")


def main():

    print("=" * 70)
    print("                TYPE EQUIVALENCE CHECKING")
    print("=" * 70)

    try:

        first_type = input("\nEnter First Type  : ")
        second_type = input("Enter Second Type : ")

        type1 = Type(first_type)
        type2 = Type(second_type)

        check_equivalence(type1, type2)

        print("\nCompiler Usage")
        print("-" * 35)
        print("1. Checks assignment compatibility.")
        print("2. Checks function parameter compatibility.")
        print("3. Validates pointer assignments.")
        print("4. Detects type mismatch errors.")
        print("5. Ensures type safety before code generation.")

    except Exception as e:

        print("\nError :", e)


if __name__ == "__main__":
    main()