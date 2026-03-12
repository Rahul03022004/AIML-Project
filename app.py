import streamlit as st
import librosa
import numpy as np
import soundfile as sf
from pydub import AudioSegment
import tempfile

st.title("🎵 AI Music Remix & Mood Generator")

st.write("Upload a song and generate a remix based on mood.")

uploaded_file = st.file_uploader("Upload Music File", type=["wav","mp3"])

mood = st.selectbox(
    "Select Mood",
    ["Happy", "Sad", "Energetic", "Calm", "Lo-fi"]
)

def remix_music(file, mood):

    y, sr = librosa.load(file, sr=None)

    if mood == "Happy":
        y = librosa.effects.time_stretch(y, rate=1.2)

    elif mood == "Sad":
        y = librosa.effects.time_stretch(y, rate=0.8)

    elif mood == "Energetic":
        y = librosa.effects.pitch_shift(y, sr=sr, n_steps=3)

    elif mood == "Calm":
        y = librosa.effects.pitch_shift(y, sr=sr, n_steps=-2)

    elif mood == "Lo-fi":
        noise = np.random.normal(0, 0.005, len(y))
        y = y + noise

    return y, sr


if uploaded_file:

    st.audio(uploaded_file)

    if st.button("Generate Remix"):

        with tempfile.NamedTemporaryFile(delete=False) as tmp:

            tmp.write(uploaded_file.read())

            y, sr = remix_music(tmp.name, mood)

            output_file = "remix_output.wav"

            sf.write(output_file, y, sr)

        st.success("Remix Generated!")

        st.audio(output_file)

        with open(output_file, "rb") as file:

            st.download_button(
                label="Download Remix",
                data=file,
                file_name="remix.wav",
                mime="audio/wav"
            )