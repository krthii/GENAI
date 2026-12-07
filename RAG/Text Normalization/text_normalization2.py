import re
import string
import emoji
import contractions
import html
import nltk
import spacy

from textblob import TextBlob
from langchain_community.document_loaders import TextLoader

from nltk.stem import (
    PorterStemmer,
    SnowballStemmer,
    LancasterStemmer,
    WordNetLemmatizer,
)
from nltk.tokenize import word_tokenize
from nltk.corpus import wordnet


class TextNormalization:
    def __init__(self, file_path):
        self.file_path = file_path

        loader = TextLoader(self.file_path, encoding="utf-8")
        documents = loader.load()
        self.data = documents[0].page_content

        # Load the spaCy model once and reuse it.
        self.nlp = spacy.load("en_core_web_sm")

    # 1. Lowercase and strip
    def lowercase_strip(self):
        return self.data.lower().strip()

    # 2. Remove extra spaces
    def remove_extra_spaces(self):
        return re.sub(r"\s+", " ", self.data).strip()

    # 3. Remove URLs and domain names
    def remove_urls(self):
        pattern = r"https?://\S+|www\.\S+|\b[\w-]+(?:\.[\w-]+)+(?:/\S*)?"
        return re.sub(pattern, " ", self.data)

    # 4. Remove HTML tags and decode HTML entities
    def remove_html(self):
        data = re.sub(r"<[^>]+>", " ", self.data)
        return html.unescape(data)

    # 5. Remove special characters
    def remove_special_characters(self):
        return re.sub(r"[^a-z0-9. ]", " ", self.data.lower())

    # 6. Remove duplicate paragraphs (ignores case and whitespace differences)
    def remove_duplicate_paragraphs(self):
        paragraphs = re.split(r"\n\s*\n", self.data)
        unique_paragraphs = []
        seen = set()

        for paragraph in paragraphs:
            paragraph = re.sub(r"\s+", " ", paragraph).strip()
            key = paragraph.casefold()

            if key and key not in seen:
                seen.add(key)
                unique_paragraphs.append(paragraph)

        return "\n\n".join(unique_paragraphs)

    # 7. Remove emojis
    def remove_emojis(self):
        return emoji.replace_emoji(self.data, " ")

    # 8. Expand contractions
    def expand_contractions(self):
        return contractions.fix(self.data)

    # 9. Correct spelling
    def correct_spelling(self):
        return str(TextBlob(self.data).correct())

    # 10. Remove punctuation
    def remove_punctuation(self):
        return re.sub(
            f"[{re.escape(string.punctuation)}]",
            " ",
            self.data,
        )

    # 11.1 Porter stemming
    def porter_stemming(self):
        stemmer = PorterStemmer()
        return " ".join(stemmer.stem(token) for token in self.data.split())

    # 11.2 Lancaster stemming
    def lancaster_stemming(self):
        stemmer = LancasterStemmer()
        return " ".join(stemmer.stem(token) for token in self.data.split())

    # 11.3 Snowball stemming
    def snowball_stemming(self):
        stemmer = SnowballStemmer("english")
        return " ".join(stemmer.stem(token) for token in self.data.split())

    def stemming_menu(self):
        print(
            """
===== STEMMING METHODS =====
1. Porter Stemmer
2. Lancaster Stemmer
3. Snowball Stemmer
"""
        )
        choice = input("Select stemming method: ")

        match choice:
            case "1":
                return self.porter_stemming()
            case "2":
                return self.lancaster_stemming()
            case "3":
                return self.snowball_stemming()
            case _:
                return "Invalid stemming choice!"

    # 12.1 NLTK POS-based lemmatization
    def nltk_lemmatization(self):
        lemmatizer = WordNetLemmatizer()

        data = self.data.split()
        result = []

        for token in data:
            result.append(lemmatizer.lemmatize(token))

        return " ".join(result)

    # 12.2 spaCy lemmatization
    def spacy_lemmatization(self):
        tokens = self.nlp(self.data.lower())
        return " ".join(token.lemma_ for token in tokens)

    def lemmatization_menu(self):
        print(
            """
===== LEMMATIZATION METHODS =====
1. NLTK Lemmatization
2. spaCy Lemmatization
"""
        )
        choice = input("Select lemmatization method: ")

        match choice:
            case "1":
                return self.nltk_lemmatization()
            case "2":
                return self.spacy_lemmatization()
            case _:
                return "Invalid lemmatization choice!"

    # 13. Apply all cleaning methods, then show stemming and lemmatization.
    def apply_all(self):
        # Run the cleaning methods one after another on the current text.
        self.data = self.remove_html()
        self.data = self.remove_urls()
        self.data = self.remove_emojis()
        self.data = self.remove_duplicate_paragraphs()
        self.data = self.expand_contractions()
        self.data = self.lowercase_strip()
        self.data = self.remove_special_characters()
        self.data = self.remove_punctuation()
        self.data = self.remove_extra_spaces()

        # Keep the cleaned text as the current data.
        cleaned_data = self.data

        # Generate both results from the same cleaned text.
        stemmed_result = self.snowball_stemming()

        self.data = cleaned_data
        lemmatized_result = self.spacy_lemmatization()

        return (
            "========== SNOWBALL STEMMING ==========\\n"
            + stemmed_result
            + "\\n\\n========== SPACY LEMMATIZATION ==========\\n"
            + lemmatized_result
        )

    def menu(self):
        while True:
            print(
                """
========== TEXT NORMALIZATION ==========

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
11. Stemming
12. Lemmatization
13. Apply All Methods

0. Exit
"""
            )

            choice = input("Enter your choice: ").strip()

            if choice == "0":
                print("Program terminated!")
                break

            match choice:
                case "1":
                    result = self.lowercase_strip()
                case "2":
                    result = self.remove_extra_spaces()
                case "3":
                    result = self.remove_urls()
                case "4":
                    result = self.remove_html()
                case "5":
                    result = self.remove_special_characters()
                case "6":
                    result = self.remove_duplicate_paragraphs()
                case "7":
                    result = self.remove_emojis()
                case "8":
                    result = self.expand_contractions()
                case "9":
                    result = self.correct_spelling()
                case "10":
                    result = self.remove_punctuation()
                case "11":
                    result = self.stemming_menu()
                case "12":
                    result = self.lemmatization_menu()
                case "13":
                    result = self.apply_all()
                case _:
                    print("Invalid choice! Select a number from 0 to 13.")
                    continue

            # Save the result so the next selected method works on the
            # already-processed text instead of starting from the source text.
            # Apply All displays separate outputs, so it does not replace self.data.
            if not str(result).startswith("Invalid"):
                if choice != "13":
                    self.data = result

            print("\n========== RESULT ==========")
            print(result)
            print("============================")


if __name__ == "__main__":
    normalizer = TextNormalization("note.txt")
    normalizer.menu()
