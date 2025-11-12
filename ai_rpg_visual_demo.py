
import openai, streamlit as st, json, random, requests
from PIL import Image
from io import BytesIO

openai.api_key = "YOUR_API_KEY_HERE"

if "story_text" not in st.session_state: st.session_state.story_text = ""

def generate_story(prompt):
    response = openai.Completion.create(engine="text-davinci-003", prompt=prompt, max_tokens=150)
    story = response.choices[0].text.strip()
    st.session_state.story_text += story + "\n"
    return story

st.title("AI Visual RPG Adventure")
player_input = st.text_input("Your action")
if st.button("Submit Action") and player_input.strip():
    story = generate_story(player_input)
    st.text_area("Story so far", value=st.session_state.story_text, height=300)
