
import re
import string
import emoji
import contractions
import nltk
import spacy

from textblob import TextBlob
from nltk.stem import (
    PorterStemmer,
    LancasterStemmer,
    SnowballStemmer,
    WordNetLemmatizer
)



class TextNormalizer:

    def __init__(self, data):
        self.data = data
        self.nlp = None

    
    def lowercase(self):
        self.data = self.data.lower().strip()

    
    def remove_extra_spaces(self):
        self.data = re.sub(r"\s+", " ", self.data).strip()

    
    def remove_urls(self):
        self.data = re.sub(
            r"https?://\S+|www\.\S+",
            "",
            self.data
        )

    
    def remove_html_tags(self):
        self.data = re.sub(r"<[^>]+>", " ", self.data)

    
    def remove_special_characters(self):
        self.data = re.sub(r"[^a-zA-Z0-9 .]", "", self.data)

    
    def remove_duplicate_sentences(self):
        sentences = re.split(r"(?<=[.!?])\s+", self.data)

        updated_data = []

        for sentence in sentences:
            if sentence not in updated_data:
                updated_data.append(sentence)

        self.data = " ".join(updated_data)

    
    def remove_emojis(self):
        self.data = emoji.replace_emoji(self.data, "")

    
    def expand_contractions(self):
        self.data = contractions.fix(self.data)

    
    def correct_spelling(self):
        text = TextBlob(self.data)
        self.data = str(text.correct())

    
    def remove_punctuation(self):
        punc = string.punctuation
        self.data = re.sub(
            f"[{re.escape(punc)}]",
            "",
            self.data
        )

    
    def stemming(self, method="porter"):

        if method == "porter":
            stemmer = PorterStemmer()

        elif method == "lancaster":
            stemmer = LancasterStemmer()

        elif method == "snowball":
            stemmer = SnowballStemmer("english")

        else:
            raise ValueError("Invalid stemming method")

        words = self.data.split()

        self.data = " ".join(
            stemmer.stem(word) for word in words
        )

    
    def nltk_lemmatization(self):

        lemmatizer = WordNetLemmatizer()

        words = self.data.split()

        self.data = " ".join(
            lemmatizer.lemmatize(word) for word in words
        )

    
    def spacy_lemmatization(self):

        if self.nlp is None:
            self.nlp = spacy.load("en_core_web_sm")

        doc = self.nlp(self.data)

        self.data = " ".join(
            token.lemma_ for token in doc
            if not token.is_space
        )

    
    def final_cleaned_text(self, normalization="none"):
        self.remove_html_tags()
        self.remove_urls()
        self.lowercase()
        self.expand_contractions()
        self.remove_emojis()
        # self.correct_spelling()
        self.remove_punctuation()
        self.remove_extra_spaces()
        self.remove_duplicate_sentences()
        # self.remove_special_characters()
        
        
        
        

        # Apply selected normalization
        if normalization == "stemming":
            self.stemming()

        elif normalization == "nltk":
            self.nltk_lemmatization()

        elif normalization == "spacy":
            self.spacy_lemmatization()

        return self.data



# with open("note.txt", "r", encoding="utf-8") as file:
# data = file.read()


# Create object


# Get final cleaned text
if __name__ == "__main__":

    data = '''RAG(Retrieval Augmented Generation)
😒😒😒😒😒😒😒😒😒😒😒😒😒😒

WHAT is RAG?

RAG IS A                   TECHNIQUE THAT RETREIVES  THE RELEVENT INFORMATION FROM THE EXTERNAL SOURCE AND USED TO GENERATE INFORMATION ACCURATE,
CONTEXT BASED BY USING LLM.

 
WHY IS IT USED?

Chatbots
Chatbots + AI Agents
Chatbots + MCP(Model Context protocol)


Visit https://google.com and www.youtube.com
WHY IS IT USED?

<html>    hi hello </ html>'''

    obj = TextNormalizer(data)

    result = obj.final_cleaned_text(normalization="none")

    print(result)
