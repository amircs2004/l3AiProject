import Tokenisation
import steaming      
import freaquence   

import streamlit as st
import Tokenisation
import steaming     
import visualisation 



with open(r'c:\Users\User\L3AiProjectAcadB\project\corpus.txt', 'r', encoding='utf-8') as file:
    user_text = file.read()

# 2. Talk to Tokenisation
clean_tokens = Tokenisation.tokenize(user_text)

# 3. Talk to Stemming (Pass the clean_tokens here)
stemmed_tokens = steaming.apply_stemming(clean_tokens)

# 4. Talk to Frequency (Pass the stemmed_tokens here)
top_words = freaquence.word_freq(stemmed_tokens, n=10)
top_bigrams = freaquence.ngrams(stemmed_tokens, n=2)
collocations = freaquence.collocations_pmi(stemmed_tokens)
if user_text:
    # STEP 1: Get clean tokens from Tokenisation.py
    clean_tokens = Tokenisation.tokenize(user_text)
    
    # STEP 2: Get stemmed tokens from steaming.py
    # We pass the result of STEP 1 into STEP 2
    stemmed_tokens = steaming.apply_stemming(clean_tokens)
    
    # STEP 3: Send the final list to the Visualisation file
    # This is how the file "uses" the results of the others
    visualisation.display_visuals(stemmed_tokens)

print("Top Stemmed Words:", top_words)