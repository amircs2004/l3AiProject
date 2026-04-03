from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import nltk
def get_cleaned_tokens(text):
    tokens = word_tokenize(text)
    tokens = [word.lower() for word in tokens]
    stop_words = set(stopwords.words('english'))
    # This result will be 'handed off' to the next file
    return [w for w in tokens if w.isalpha() and w not in stop_words] 

def tokenize(text):
    tokens = word_tokenize(text)               
    tokens = [word.lower() for word in tokens] 
    stop_words = set(stopwords.words('english'))
    clean_tokens = [w for w in tokens if w.isalpha() and w not in stop_words] 
    return clean_tokens