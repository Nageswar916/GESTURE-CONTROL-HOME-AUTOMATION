import asyncio
from deepgram import Deepgram

# Replace 'YOUR_DEEPGRAM_API_KEY' with your actual Deepgram API key
DEEPGRAM_API_KEY = 'f3f269492ae25a306ca9f48a02d6aaf4c649ffea'
AUDIO_FILE_PATH = 'music.wav'  # Path to your audio file

async def transcribe_audio():
    # Initialize the Deepgram client
    deepgram = Deepgram(DEEPGRAM_API_KEY)

    # Read the audio file
    with open(AUDIO_FILE_PATH, 'rb') as audio_file:
        # Send the audio file to Deepgram for transcription
        response = await deepgram.transcription.pre_recorded(audio_file, {'punctuate': True})

    # Print the transcription result
    print("Transcription:")
    print(response['channel']['alternatives'][0]['transcript'])

# Run the async function
if __name__ == "__main__":
    asyncio.run(transcribe_audio())