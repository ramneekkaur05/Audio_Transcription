import os
import assemblyai as aai
import streamlit as st

def transcribe_audio(file):
    try:
        transcriber = aai.Transcriber()
        transcript = transcriber.transcribe(file)
        if transcript.status == aai.TranscriptStatus.error:
            st.error(f"Transcription failed: {transcript.error}")
            return None
        return transcript.text
    except Exception as e:
        st.error(f"An error occured with AssemblyAI: {e}")

#Streamlit UI
st.set_page_config(page_title="transcription",page_icon="🎙️",layout="centered")

#sidebar
st.sidebar.title("Configuration 🔑")
api_key = st.sidebar.text_input("Enter your assemblyai API key", type="password",help="Get your api key from https://www.assemblyai.com/dashboard/signup ")

st.sidebar.header("Upload your audio file")
uploaded_file = st.sidebar.file_uploader("Choose an audio file (.mp4, .wav, .m4a)", type = ["mp3","wav","m4a"])

# main content area
st.title("Audio Transcription App 🎙️")
st.markdown("Upload an audion file in sidebar to get started")

if api_key:
    aai.settings.api_key = api_key
    if uploaded_file is not None:
        st.header("Transcription from uploaded file")
        st.audio(uploaded_file, format="audio/wav")

        with open(uploaded_file.name, "wb")as f:
            f.write(uploaded_file.getbuffer())

        with st.spinner("Transcribing audio...may take few a moment. ⏳"):
            transcript_text = transcribe_audio(uploaded_file)

        if transcript_text:
            st.success("Transcription completed successfully!")
            st.text_area("Transcript", transcript_text, height=300)

        os.remove(uploaded_file.name)

else:
    st.warning("Please ener your AssemblyAI API key in the sidebar to proceed.")

        
