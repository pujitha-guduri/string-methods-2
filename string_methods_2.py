# 1. Clean String
def clean_string(text):
    return text.strip().lower()


# 2. Extract Substring
def extract_substring(text, start_index):
    return text[start_index:]


# 3. Replace Vowels
def replace_vowels(text):
    vowels = "aeiouAEIOU"
    result = ""

    for ch in text:
        if ch in vowels:
            result += "*"
        else:
            result += ch

    return result


# 4. Split String into Words
def split_words(text):
    return text.split()


# 5. Join List Elements
def join_elements(items):
    return ",".join(items)


# 6. Testing the Functions
print("----- clean_string -----")
print(clean_string("   Hello Python   "))

print("\n----- extract_substring -----")
print(extract_substring("Programming", 3))

print("\n----- replace_vowels -----")
print(replace_vowels("Python Programming"))

print("\n----- split_words -----")
print(split_words("Python is easy to learn"))

print("\n----- join_elements -----")
fruits = ["Apple", "Banana", "Mango", "Orange"]
print(join_elements(fruits))