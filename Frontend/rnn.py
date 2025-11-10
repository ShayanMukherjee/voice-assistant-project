import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense
from tensorflow.keras.optimizers import Adam

file_path = (r"C:\Users\sayan\Downloads\next_word.txt")
with open(file_path, 'r', encoding='utf-8') as file:
    corpus = file.read().lower()

print("--- Sample Corpus Preview ---")
print(corpus[:500])

tokenizer = Tokenizer()
tokenizer.fit_on_texts([corpus])
vocab_size = len(tokenizer.word_index) + 1
print(f"\nTotal Unique Words (Vocabulary Size): {vocab_size}")

token_list = tokenizer.texts_to_sequences([corpus])[0]

ngram_sequences = []
for i in range(1, len(token_list)):
    sequence = token_list[:i+1]
    ngram_sequences.append(sequence)

max_sequence_len = max([len(x) for x in ngram_sequences])
padded_sequences = np.array(pad_sequences(ngram_sequences, maxlen=max_sequence_len, padding='pre'))

predictors = padded_sequences[:, :-1]
labels = padded_sequences[:, -1]

categorical_labels = tf.keras.utils.to_categorical(labels, num_classes=vocab_size)

print(f"\nShape of Predictors (X): {predictors.shape}")
print(f"Shape of Labels (y): {categorical_labels.shape}")

model = Sequential()
model.add(Embedding(vocab_size, 90, input_length=max_sequence_len-1))
model.add(LSTM(150))
model.add(Dense(vocab_size, activation='softmax'))

optimizer = Adam(learning_rate=0.01)
model.compile(loss='categorical_crossentropy', optimizer=optimizer, metrics=['accuracy'])
model.summary()

print("\n--- Starting Model Training ---")
history = model.fit(predictors, categorical_labels, epochs=80, verbose=1)
print("--- Model Training Finished ---")

def generate_text_sequence(prompt_text, words_to_generate=10):
    current_text = prompt_text
    for _ in range(words_to_generate):
        token_sequence = tokenizer.texts_to_sequences([current_text])[0]
        padded_token_sequence = pad_sequences([token_sequence], maxlen=max_sequence_len-1, padding='pre')
        
        predicted_index = np.argmax(model.predict(padded_token_sequence, verbose=0))
        
        output_word = ""
        for word, index in tokenizer.word_index.items():
            if index == predicted_index:
                output_word = word
                break
        
        current_text += " " + output_word
    return current_text

print("\n--- Generated Text Output ---")
generated_text = generate_text_sequence("the city", words_to_generate=15)
print(generated_text)