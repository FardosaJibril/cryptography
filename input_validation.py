def validate_input(text):
    if len(text) == 0:
        return "Error: Input cannot be empty"
    elif len(text) < 5:
        return "Error: Input too short (minimum 5 characters)"
    elif not text.replace(" ", "").isalpha():
        return "Error: Only letters allowed"
    else:
        return "Valid input"

user_input = input("Enter text to encrypt: ")

result = validate_input(user_input)

print(result)