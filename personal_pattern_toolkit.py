# Function to validate number input
def get_valid_number():

    while True:

        number = int(input("Enter a number between 3 and 9: "))

        if 3 <= number <= 9:
            return number

        else:
            print("Invalid input. Please enter a number between 3 and 9.")

# Function to generate personal code
def generate_personal_code(student_id, keyword):

    first_letter = keyword[0].upper()

    last_letter = keyword[-1].upper()

    personal_code = first_letter + "-" + student_id + "-" + last_letter

    return personal_code

# Function to count character frequency
def count_character_frequency(name):

    frequency = {}

    name = name.replace(" ", "").lower()

    for char in name:

        if char in frequency:
            frequency[char] += 1

        else:
            frequency[char] = 1

    return frequency





# Function to find unique vowels and consonants
def find_unique_vowels_consonants(text):

    vowels = "aeiou"

    unique_vowels = set()

    unique_consonants = set()

    text = text.lower()

    for char in text:

        if char.isalpha():

            if char in vowels:
                unique_vowels.add(char)

            else:
                unique_consonants.add(char)

    return unique_vowels, unique_consonants





# Function to check balanced brackets using stack

def check_balanced_brackets(expression):

    stack = []

    bracket_pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in expression:

        if char in "([{":
            stack.append(char)

        elif char in ")]}":

            if len(stack) == 0:
                return False

            top = stack.pop()

            if top != bracket_pairs[char]:
                return False

    return len(stack) == 0



# Function to process keyword queue
def process_keyword_queue(keyword):

    queue = []

    for char in keyword:

        task = "Analyse " + char

        queue.append(task)

    print("\nQueue Processing:")

    while len(queue) > 0:

        current_task = queue.pop(0)

        print("Processing:", current_task)




# Function to print number pattern

def print_number_pattern(number):

    print("\nNumber Pattern:")

    for i in range(1, number + 1):

        for j in range(1, i + 1):

            print(j, end=" ")

        print()

# Recursive function for digit sum
def recursive_digit_sum(student_id):

    if len(student_id) == 1:
        return int(student_id)

    return int(student_id[0]) + recursive_digit_sum(student_id[1:])



# Function to display all results
def display_summary(student_id,
                    full_name,
                    keyword,
                    number,
                    bracket_expression):

    # Personal Code
    personal_code = generate_personal_code(student_id, keyword)

    print("\nPersonal Code:", personal_code)

    # Character Frequency
    frequency = count_character_frequency(full_name)

    print("\nCharacter Frequency:")

    for char, count in frequency.items():

        print(char, ":", count)

    # Unique Vowels and Consonants
    combined_text = full_name + keyword

    vowels, consonants = find_unique_vowels_consonants(combined_text)

    print("\nUnique Vowels:",
          ", ".join(sorted(vowels)))

    print("Unique Consonants:",
          ", ".join(sorted(consonants)))

    # Bracket Checking
    result = check_balanced_brackets(bracket_expression)

    if result:
        print("\nBalanced Brackets: Yes")

    else:
        print("\nBalanced Brackets: No")

    # Queue Processing
    process_keyword_queue(keyword)

    # Number Pattern
    print_number_pattern(number)

    # Recursive Digit Sum
    digit_sum = recursive_digit_sum(student_id)

    print("\nRecursive Digit Sum of Student ID:",
          digit_sum)
# Main Program


print("===== Personal Pattern Toolkit =====")

student_id = input("Enter Student ID: ")

full_name = input("Enter Full Name: ")

keyword = input("Enter Keyword: ")

number = get_valid_number()

bracket_expression = input("Enter bracket expression: ")

display_summary(student_id,
                full_name,
                keyword,
                number,
                bracket_expression)
