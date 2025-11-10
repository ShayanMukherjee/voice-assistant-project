import json
import pickle
import numpy as np
import nltk
from nltk.stem import WordNetLemmatizer
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from tensorflow.keras.optimizers import SGD
import os

# Create directories if they don't exist
if not os.path.exists('backend/trained_model'):
    os.makedirs('backend/trained_model')

# Download NLTK data (if not already downloaded)
# NEW, CORRECTED CODE
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    print("Downloading 'punkt' package...")
    nltk.download('punkt')
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    print("Downloading 'wordnet' package...")
    nltk.download('wordnet')
lemmatizer = WordNetLemmatizer()

# 1. Load and Preprocess Data
words = []
tags = []
documents = []
ignore_letters = ['?', '!', '.', ',']

with open('backend/nlu/data.json', 'r') as file:
    intents = json.load(file)

for intent in intents['intents']:
    for pattern in intent['patterns']:
        word_list = nltk.word_tokenize(pattern)
        words.extend(word_list)
        documents.append((word_list, intent['tag']))
        if intent['tag'] not in tags:
            tags.append(intent['tag'])

words = [lemmatizer.lemmatize(word.lower()) for word in words if word not in ignore_letters]
words = sorted(list(set(words)))
tags = sorted(list(set(tags)))

pickle.dump(words, open('backend/trained_model/words.pkl', 'wb'))
pickle.dump(tags, open('backend/trained_model/tags.pkl', 'wb'))

# 2. Create Training Data (Bag of Words)
training = []
output_empty = [0] * len(tags)

for document in documents:
    bag = []
    word_patterns = document[0]
    word_patterns = [lemmatizer.lemmatize(word.lower()) for word in word_patterns]
    for word in words:
        bag.append(1) if word in word_patterns else bag.append(0)

    output_row = list(output_empty)
    output_row[tags.index(document[1])] = 1
    training.append([bag, output_row])

np.random.shuffle(training)
training = np.array(training, dtype=object)

train_x = list(training[:, 0])
train_y = list(training[:, 1])

# 3. Build and Train the Neural Network Model
model = Sequential()
model.add(Dense(128, input_shape=(len(train_x[0]),), activation='relu'))
model.add(Dropout(0.5))
model.add(Dense(64, activation='relu'))
model.add(Dropout(0.5))
model.add(Dense(len(train_y[0]), activation='softmax'))

sgd = SGD(learning_rate=0.01, decay=1e-6, momentum=0.9, nesterov=True)
model.compile(loss='categorical_crossentropy', optimizer=sgd, metrics=['accuracy'])

hist = model.fit(np.array(train_x), np.array(train_y), epochs=200, batch_size=5, verbose=1)

# 4. Save the Model
model.save('backend/trained_model/intent_model.h5', hist)

print("Model training complete and saved.")