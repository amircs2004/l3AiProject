import nltk
import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer

from project import Tokenisation



def process_cleaned_data(raw_text):
    # 1. Call the function from the other file
    # This is how the result is "returned" to this file
    tokens_from_file1 = Tokenisation.tokenize_and_clean(raw_text)
    
    # 2. Now use that result for the next step (e.g., Stemming)
    ps = PorterStemmer()
    stemmed_words = [ps.stem(w) for w in tokens_from_file1]
    
    return stemmed_words