import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.utils import pad_sequences

# Load dataset
with open("dataset/text.txt", "r") as file:
    data = file.read().lower()

# Tokenizer
tokenizer = Tokenizer()
tokenizer.fit_on_texts([data])

# Load model
model = load_model("models/next_word_lstm.h5")

# Input text
input_text = input("Enter text: ").lower()

# Convert to sequence
token_list = tokenizer.texts_to_sequences([input_text])[0]

# Pad sequence
max_sequence_len = model.input_shape[1] + 1

token_list = pad_sequences(
    [token_list],
    maxlen=max_sequence_len - 1,
    padding='pre'
)

# Predict
predicted = np.argmax(model.predict(token_list), axis=-1)

# Convert index to word
for word, index in tokenizer.word_index.items():
    if index == predicted:
        print("Next word prediction:", word)
        break