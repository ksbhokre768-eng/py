import win32com.client
import time

speaker = win32com.client.Dispatch("SAPI.SpVoice")

# List voices
voices = speaker.GetVoices()
print("Available voices:")
for i in range(voices.Count):
    print(f"  [{i}] {voices.Item(i).GetDescription()}")

# Pick a voice (change index to try others)
speaker.Voice = voices.Item(1)

# Set rate and volume
speaker.Rate = 3
speaker.Volume = 80

# Speak (blocking)
speaker.Speak("Hello! This is the advanced SAPI sample.")

# Speak asynchronously (non-blocking)
speaker.Speak("This line runs in the background.", 1)
time.sleep(2)

# Change speed mid-script
speaker.Rate = -2
speaker.Speak("Now speaking more slowly.")

print("Done!")   


