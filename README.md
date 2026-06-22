# 🚀 Next Word Prediction using LSTM

A Deep Learning and NLP project that predicts the next word in a sentence using an LSTM (Long Short-Term Memory) neural network.

This project is built using Python and TensorFlow with a small dataset for fast model training.

---

## 📌 Project Overview

This project demonstrates how Recurrent Neural Networks (RNN) and LSTM models can be used for sequence prediction in Natural Language Processing (NLP).

The model learns sentence patterns from a text dataset and predicts the most probable next word based on user input.

### Example

Input  : deep learning
Output : is

---

## 🧠 Technologies Used

* Python
* TensorFlow
* NumPy
* LSTM (Long Short-Term Memory)
* NLP Tokenization

---

## 📂 Project Structure

```text
next_word_prediction/
│
├── dataset/
│   └── text.txt
│
├── models/
│   └── next_word_lstm.h5
│
├── train.py
├── predict.py
├── requirements.txt
└── README.md
```

---

## ⚡ Features

* Fast model training using a small dataset
* Next word prediction using LSTM
* NLP preprocessing and tokenization
* Sequence generation using text data
* Beginner-friendly deep learning project
* Lightweight and easy to run

---

## 📦 Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/next_word_prediction.git
cd next_word_prediction
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

OR

```bash
pip install tensorflow numpy
```

---

## ▶️ Train the Model

Run the following command:

```bash
python train.py
```

The trained model will be saved inside the `models/` folder.

---

## 🔮 Run Prediction

Execute:

```bash
python predict.py
```

### Example Output

```text
Enter text: deep learning
Next word prediction: is
```

---

## 📄 Dataset

The project uses a small custom text dataset located in:

```text
dataset/text.txt
```

The dataset contains simple Artificial Intelligence and Deep Learning related sentences for quick training.

---

## 🧠 Model Architecture

The model consists of:

1. Embedding Layer
2. LSTM Layer
3. Dense Output Layer with Softmax Activation

---

## 📊 Learning Concepts

This project helps understand:

* Natural Language Processing (NLP)
* Tokenization
* Sequence Modeling
* Recurrent Neural Networks (RNN)
* Long Short-Term Memory (LSTM)
* Text Prediction
* Deep Learning Fundamentals

---

## 🚀 Future Improvements

* Add GUI using Tkinter
* Build web app using Streamlit
* Add larger datasets
* Implement GRU model
* Add top-3 word predictions
* Improve model accuracy
* Deploy as a web application

---

## 🎯 Applications

* Smart Keyboard Suggestions
* Chatbots
* Text Auto Completion
* NLP Research
* AI Writing Assistants

---

## 👨‍💻 Author

Developed as a Deep Learning mini project using RNN and LSTM architectures.

---

## ⭐ Conclusion

This project demonstrates how LSTM networks can effectively learn text sequences and predict the next word using a lightweight dataset and fast training process.

It is an excellent beginner-friendly NLP project for understanding sequence prediction in Deep Learning.
