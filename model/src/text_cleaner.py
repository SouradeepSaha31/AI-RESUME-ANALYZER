from pdf_parser import extract_text_from_pdf, extract_text_from_docx
import re
import nltk
from nltk.corpus import wordnet
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

def fix_character_spacing(text):
    lines = text.splitlines() # Process each line separately

    cleaned_lines = []

    for line in lines:

        line = re.sub(r'(?<=\w) (?=\w)', '', line) # Remove spaces between characters
        line = re.sub(r' {2,}', ' ', line) # Replace multiple spaces with one space
        line = line.strip() # Remove leading/trailing spaces

        if line:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)

import re

def clean_text(text):

    text = text.lower() # Convert to lowercase
    text = re.sub(r'[^\w\s\n\r]', ' ', text)  # 1. Remove special characters but DO NOT remove newlines (\n)
    text = re.sub(r'[ \t]+', ' ', text) # 2. Remove extra horizontal spaces (spaces and tabs) but keep enters
    text = re.sub(r'[\r\n]+', '\n', text) # 3. Remove extra blank lines if there are more than two in a row
    text = '\n'.join([line.strip() for line in text.splitlines()]) # 4. Strip leading/trailing whitespace from each individual line
    
    return text


def tokenize(text):
    return word_tokenize(text)

def remove_stopwords(tokens):
    stopword = set(stopwords.words("english"))
    filtered_tokens = []

    for token in tokens:
        if token.lower() not in stopword:
            filtered_tokens.append(token)
    return filtered_tokens

def lemmatize_tokens(tokens):
    lemmatizer = WordNetLemmatizer()

    lemmatized_tokens = []

    for token, tag in nltk.pos_tag(tokens):

        if tag.startswith("J"):
            pos = wordnet.ADJ
        elif tag.startswith("V"):
            pos = wordnet.VERB
        elif tag.startswith("N"):
            pos = wordnet.NOUN
        elif tag.startswith("R"):
            pos = wordnet.ADV
        else:
            pos = wordnet.NOUN

        lemma = lemmatizer.lemmatize(token, pos = pos)
        lemmatized_tokens.append(lemma)
    
    return lemmatized_tokens

def final_cleaner(rawText):
    plainedText = fix_character_spacing(rawText)
    # print("1--------" + plainedText)
    cleanedText = clean_text(plainedText)
    # print("2--------" + cleanedText)
    tokens = tokenize(cleanedText)
    # print("3--------")
    # print(len(tokens))
    stopWordRemovedTokens = remove_stopwords(tokens)
    # print("4---------")
    # print(len(stopWordRemovedTokens))
    lemmatizedTokens = lemmatize_tokens(stopWordRemovedTokens)
    # print("5---------")
    # print(len(lemmatizedTokens))


    return (plainedText, cleanedText, lemmatizedTokens)


# raw_text = extract_text_from_pdf("./data/resumes/resume1.pdf")
# cleanedText, lemmatizedTokens = final_cleaner(raw_text)
# print(cleanedText)
# print(lemmatizedTokens)