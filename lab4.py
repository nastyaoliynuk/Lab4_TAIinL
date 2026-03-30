import streamlit as st
from gtts import gTTS
import os

# Налаштування сторінки
st.set_page_config(page_title="AI Voice Generator")

st.title("Генератор мовлення ")
st.subheader("Лабораторна робота №4")

# Поле для введення тексту
user_input = st.text_area("Введіть текст для озвучення:", "Привіт! Це мій веб-додаток для генерації мовлення.")

# Вибір мови
lang = st.selectbox("Оберіть мову:", ["uk", "en", "pl", "de"])

if st.button("Перетворити на звук"):
    if user_input.strip():
        with st.spinner("Генерую аудіо..."):
            try:
                # 1. Створюємо об'єкт gTTS
                tts = gTTS(text=user_input, lang=lang)
                
                # 2. Зберігаємо у тимчасовий файл
                file_path = "output.mp3"
                tts.save(file_path)
                
                # 3. Відтворюємо у браузері
                audio_file = open(file_path, 'rb')
                audio_bytes = audio_file.read()
                st.audio(audio_bytes, format='audio/mp3')
                
                # Кнопка для завантаження файлу
                st.download_button(label="Скачати MP3", data=audio_bytes, file_name="speech.mp3", mime="audio/mp3")
                
                audio_file.close()
            except Exception as e:
                st.error(f"Сталася помилка: {e}")
    else:
        st.warning("Будь ласка, введіть хоча б одне слово.")

