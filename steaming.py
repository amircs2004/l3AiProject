from nltk.stem import WordNetLemmatizer
import nltk

# Download the required dictionary
nltk.download('wordnet')

# This is your "tool"
lemmatizer = WordNetLemmatizer()

def apply_stemming(tokens):
    stemmed = [] # This is your "list"
    for word in tokens:
        # FIX: Call lemmatizer (the tool), not stemmed (the list)
        lemmed_word = lemmatizer.lemmatize(word) 
        stemmed.append(lemmed_word)
    return stemmed