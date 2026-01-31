from google.cloud import speech_v1 as speech
import io
import os

#Path to audio file
AUDIO_FILE = "audio/lecture1.wav"

#Create speech-to-text client
client = speech.SpeechClient()

#Read the audio file as binary
with open(AUDIO_FILE, "rb") as audio_file:
    audio_content = audio_file.read()


#Wrap Audio for Speech API Call
audio = speech.RecognitionAudio(uri="gs://bucketaudio123/lecture1.wav")

#Configure recognition
config = speech.RecognitionConfig(
    encoding = speech.RecognitionConfig.AudioEncoding.LINEAR16, #lossless uncompressed 16-bit audio format
    sample_rate_hertz=16000,
    language_code="en-US"
)




#send Audio to Google for Recognition
response = client.recognize(
    config = config,
    audio = audio
)

#Save transcript to a folder named "transcripts"
os.makedirs("transcripts", exist_ok=True)

with open("transcripts/lecture1.txt", "w") as f:
    for result in response.results:
        f.write(result.alternatives[0].transcript + "\n")









