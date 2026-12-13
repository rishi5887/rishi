from gtts import gTTS
text = input("enter the text which you want to convert into a speech: ")
tts = gTTS(text=text, lang='en')
tts.save("voice.mp3")
print("saved")