import gtts
from playsound import playsound
import os 
import time


audio_file = 'file.mp3'
lingua = 'pt'
linha = input("digite o que ques pra ela falar : ")
linha = linha.strip()

frase = gtts.gTTS(linha, lang=lingua)
frase.save(audio_file)
playsound('alert.mp3')
playsound(audio_file)
time.sleep(0,5)
if os.path.exists(audio_file) :
    os.remove(audio_file)