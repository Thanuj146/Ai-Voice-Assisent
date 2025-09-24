import json
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import random
import numpy as np

with open("intents.json") as file:
    data = json.load(file)

model = load_model("chat_model.h5")

with open("tokenizer.pkl", "rb") as f:
    tokenziers = pickle.load(f)

with open("label_encoder.pkl", "rb") as encoder_file:
    label_encoders = pickle.load(encoder_file)


while True:
    input_text = input("Enter your command-->")
    padded_sequences = pad_sequences(tokenziers.texts_to_sequences([input_text]), maxlen=20,truncating='post')
    result = model.predict(padded_sequences)
    tag = label_encoders.inverse_transform([np.argmax(result)])

    for i in data['intents']:
        if i['tag'] == tag:
            print(np.random.choice(i['responses']))
