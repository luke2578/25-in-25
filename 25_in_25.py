import streamlit as st
import re

# --- CONFIGURATION & DATA ---
st.set_page_config(page_title="25 from 25 Quiz", page_icon="🎬")

# The list of movies with generated tricky hints
# Each item is a dictionary with 'title', 'aliases' (for easier guessing), and 'hint'.
MOVIE_DATA = [
    {"title": "Before Sunset", "hint": "A walk in Paris."},
    {"title": "Dredd", "hint": "Involves justice in a mega-block."},
    {"title": "Tangled", "hint": "A frying pan is the weapon of choice."},
    {"title": "Stardust", "hint": "A Matthew Vaughan film."},
    {"title": "City of God", "hint": "Chasing chickens."},
    {"title": "Mar Adentro/The Sea Inside", "hint": "Fighting for the right to end it all in Spain.", "aliases": ["mar adentro", "the sea inside"]},
    {"title": "Gladiator", "hint": "Ridley's finest."},
    {"title": "Team America", "hint": "Puppets saving the world, explicitly."},
    {"title": "Hot Fuzz", "hint": "For the greater good."},
    {"title": "Eternal Sunshine of the Spotless Mind", "hint": "A film about mind rubbers."},
    {"title": "The Social Network", "hint": "Fincher favourite."},
    {"title": "Paddington 2", "hint": "I don't do nothing for no-one for nothing."},
    {"title": "The Handmaiden", "hint": "A conman, an heiress, and a double-cross in Korea."},
    {"title": "In the Mood for Love", "hint": "Slow motion, noodle runs, and unrequited longing."},
    {"title": "Babylon", "hint": "Silent films meet sound in chaotic 1920s Hollywood."},
    {"title": "The Fellowship of the Ring", "hint": "...and I'm coming with you.", "aliases": ["Lord of the Rings: The Fellowship of the Ring", "Lord of the Rings - The Fellowship of the Ring", "Fellowship"]},
    {"title": "Inception", "hint": "A dream within a dream within a..."},
    {"title": "Hugo", "hint": "A silent automaton."},
    {"title": "Loving Vincent", "hint": "Every frame is a hand-painted oil painting."},
    {"title": "Her", "hint": "Also stars Chris Pratt."},
    {"title": "Hero", "hint": "Colors define the version of the truth in ancient China."},
    {"title": "Touching the Void", "hint": "Cutting the rope was the only choice on the mountain."},
    {"title": "The Fall", "hint": "A stuntman tells a fantastical story to a girl."},
    {"title": "Casino Royale", "hint": "A high-stakes poker game reboots a spy franchise."},
    {"title": "The Count of Monte Cristo (2024)", "hint": "Revenge served cold, French style.", "aliases": ["the count of monte cristo", "count of monte cristo"]}
]

# --- HELPER FUNCTIONS ---

def normalize(text):
    """Simple normalization to make guessing easier (lowercase, remove special chars)."""
    return re.sub(r'[^a-zA-Z0-9\s]', '', text.lower()).strip()

def check_guess():
    """Callback function to process the user input."""
    user_input = st.session_state.input_box
    if not user_input:
        return

    normalized_input = normalize(user_input)
    
    found_match = False
    
    for index, movie in enumerate(MOVIE_DATA):
        # Check against main title
        title_match = normalize(movie["title"]) == normalized_input
        # Check against aliases if they exist
        alias_match = False
        if "aliases" in movie:
            alias_match = any(normalize(alias) == normalized_input for alias in movie["aliases"])
        
        # If match found and not already guessed
        if (title_match or alias_match) and index not in st.session_state.guessed_indices:
            st.session_state.guessed_indices.add(index)
            st.session_state.last_message = f"✅ Correct! You found **{movie['title']}**."
            found_match = True
            break
        elif (title_match or alias_match) and index in st.session_state.guessed_indices:
            st.session_state.last_message = f"⚠️ You already found **{movie['title']}**!"
            found_match = True
            break
            
    if not found_match:
        st.session_state.last_message = f"❌ '{user_input}' is not on the list."

    # Clear input box
    st.session_state.input_box = ""

# --- INITIALIZE STATE ---
if "guessed_indices" not in st.session_state:
    st.session_state.guessed_indices = set()
if "last_message" not in st.session_state:
    st.session_state.last_message = "Start guessing!"

# --- UI LAYOUT ---

st.title("My Top 25 Movies")
st.markdown("Can you guess my **25 from 25**? Type a movie title below.")

# 1. Scoreboard and Status
score = len(st.session_state.guessed_indices)
total = len(MOVIE_DATA)

# Progress bar
progress = score / total
st.progress(progress)
st.metric(label="Score", value=f"{score} / {total} Correct")

# 2. Input Area
st.text_input(
    "Guess a movie:", 
    key="input_box", 
    on_change=check_guess, 
    placeholder="Type title here and press Enter..."
)

# Feedback message area
if st.session_state.last_message:
    if "✅" in st.session_state.last_message:
        st.success(st.session_state.last_message)
    elif "❌" in st.session_state.last_message:
        st.error(st.session_state.last_message)
    else:
        st.info(st.session_state.last_message)

st.markdown("---")

# 3. The List
st.subheader("The List")

for i, movie in enumerate(MOVIE_DATA):
    # Create a container for each row
    col1, col2 = st.columns([3, 1])
    
    is_guessed = i in st.session_state.guessed_indices
    
    with col1:
        if is_guessed:
            st.markdown(f"### ✅ {i+1}. {movie['title']}")
        else:
            # Blanked out view
            st.markdown(f"### {i+1}. ▒▒▒▒▒▒▒▒▒▒▒▒")
    
    with col2:
        # Hint functionality
        if is_guessed:
             st.caption("Revealed")
        else:
            with st.expander("Show Hint"):
                st.info(movie["hint"])

# 4. Victory Condition
if score == total:
    st.balloons()

    st.success("🎉 CONGRATULATIONS! You have guessed all 25 movies!")

