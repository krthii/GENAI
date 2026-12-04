import re
import string
import emoji
import contractions
import html

from textblob import TextBlob
from langchain_community.document_loaders import TextLoader


# Load text file
loader = TextLoader("note.txt", encoding="utf-8")
documents = loader.load()

data = documents[0].page_content


# 1. Lowercase and Strip
def lowercase_strip(data):
    return data.lower().strip()


# 2. Remove Extra Spaces
def remove_extra_spaces(data):
    return re.sub(r'\s+', ' ', data).strip()


# 3. Remove URLs
def remove_urls(data):
    return re.sub(
        r'https?://\S+|www\.\S+|\b[\w-]+(?:\.[\w-]+)+(?:/\S*)?',
        ' ',
        data
    )


# 4. Remove HTML Tags
def remove_html(data):
    data = re.sub(r'<[^>]+>', ' ', data)
    data = html.unescape(data)
    return data


# 5. Remove Special Characters
def remove_special_characters(data):
    return re.sub(r'[^a-z0-9. ]', ' ', data.lower())


# 6. Remove Duplicate Paragraphs

def remove_duplicate_paragraphs(data):

    datalist = re.split(r'\n\s*\n+', data.strip())

    updated_data_list = []

    for text in datalist:

        text = text.strip()

        print(repr(text))  # Temporary debugging line

        if text and text not in updated_data_list:
            updated_data_list.append(text)

    return '\n\n'.join(updated_data_list)


# 7. Remove Emojis
def remove_emojis(data):
    return emoji.replace_emoji(data, ' ')


# 8. Expand Contractions
def expand_contractions(data):
    return contractions.fix(data)


# 9. Correct Spelling
def correct_spelling(data):
    return str(TextBlob(data).correct())


# 10. Remove Punctuation
def remove_punctuation(data):
    return re.sub(
        f'[{re.escape(string.punctuation)}]',
        ' ',
        data
    )


# Main Program
while True:

    print("""
    ===== TEXT NORMALIZATION =====

    1. Lowercase and Strip
    2. Remove Extra Spaces
    3. Remove URLs
    4. Remove HTML Tags
    5. Remove Special Characters
    6. Remove Duplicate Paragraphs
    7. Remove Emojis
    8. Expand Contractions
    9. Correct Spelling
    10. Remove Punctuation
    11. Apply All Methods
    0. Exit
    """)

    choice = input("Enter your choice: ")

    if choice == '0':
        print("Program Terminated!")
        break

    match choice:

        case '1':
            result = lowercase_strip(data)

        case '2':
            result = remove_extra_spaces(data)

        case '3':
            result = remove_urls(data)

        case '4':
            result = remove_html(data)

        case '5':
            result = remove_special_characters(data)

        case '6':
            result = remove_duplicate_paragraphs(data)

        case '7':
            result = remove_emojis(data)

        case '8':
            result = expand_contractions(data)

        case '9':
            result = correct_spelling(data)

        case '10':
            result = remove_punctuation(data)

        case '11':

            result = remove_html(data)
            result =correct_spelling(result)
            result = remove_urls(result)
            result = remove_emojis(result)
            result = remove_duplicate_paragraphs(result)
            result = expand_contractions(result)
            result = lowercase_strip(result)
            result = remove_special_characters(result)
            result = remove_punctuation(result)
            result = remove_extra_spaces(result)

        case _:
            print("Invalid choice!")
            continue

    print("\n========== RESULT ==========")
    print(result)
    print("============================")