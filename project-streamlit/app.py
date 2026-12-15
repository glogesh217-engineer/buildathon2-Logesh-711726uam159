import random
import streamlit as st

st.title("🔢 Number Guessing Game")
st.write("I picked a number between 1 and 100. Can you guess it?")

# Keep the secret number and game state between reruns
if "secret_number" not in st.session_state:
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.won = False

guess = st.number_input(
    "Enter your guess",
    min_value=1,
    max_value=100,
    step=1,
    value=50,
    disabled=st.session_state.won,
)

if st.button("Check guess", disabled=st.session_state.won):
    st.session_state.attempts += 1

    if guess == st.session_state.secret_number:
        st.session_state.won = True
        st.success(f"Correct! You got it in {st.session_state.attempts} guesses.")
    elif guess < st.session_state.secret_number:
        st.info("Too low. Try a bigger number.")
    else:
        st.info("Too high. Try a smaller number.")

if st.session_state.won and st.button("Play again"):
    for key in ("secret_number", "attempts", "won"):
        del st.session_state[key]
    st.rerun()