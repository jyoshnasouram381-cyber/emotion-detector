import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

st.title("😊 Emotion Detector")

st.write("Enter a sentence to detect emotion")

# User input
text = st.text_input("Type your sentence:")

# Simple emotion keywords
emotion_dict = {
    "Happy": ["happy", "joy", "good", "great", "awesome"],
    "Sad": ["sad", "bad", "upset", "cry", "depressed"],
    "Angry": ["angry", "mad", "hate", "annoyed"],
    "Fear": ["fear", "scared", "afraid", "nervous"],
    "Surprise": ["wow", "surprised", "amazing"]
}

def detect_emotion(text):
    scores = {emotion: 0 for emotion in emotion_dict}
    
    words = text.lower().split()
    
    for word in words:
        for emotion, keywords in emotion_dict.items():
            if word in keywords:
                scores[emotion] += 1
    
    return scores

if text:
    scores = detect_emotion(text)
    
    # Convert to DataFrame
    df = pd.DataFrame(list(scores.items()), columns=["Emotion", "Score"])
    
    st.write("### Emotion Scores")
    st.write(df)
    
    # Plot graph
    fig, ax = plt.subplots()
    ax.bar(df["Emotion"], df["Score"])
    plt.xticks(rotation=45)
    
    st.pyplot(fig)
    
    # Final emotion
    final_emotion = max(scores, key=scores.get)
    
    st.success(f"Detected Emotion: {final_emotion}")