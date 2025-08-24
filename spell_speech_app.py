import streamlit as st
from gtts import gTTS
import io
import base64
from datetime import datetime
import re


# Set page configuration
st.set_page_config(
    page_title="Text to Spelled Speech",
    page_icon="🎤",
    layout="centered"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #FF4B4B;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
        font-weight: bold;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 0.5rem;
    }
    .stButton>button:hover {
        background-color: #FF6B6B;
    }
    .download-section {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin-top: 2rem;
    }
    .accent-select {
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# App title and description
st.markdown('<h1 class="main-header">🎤 Text to Spelled Speech</h1>', unsafe_allow_html=True)
st.markdown("""
Enter text below and we'll spell it out letter by letter using different accents!
""")

# Initialize session state
if 'audio_bytes' not in st.session_state:
    st.session_state.audio_bytes = None
if 'filename' not in st.session_state:
    st.session_state.filename = None

# Accent options dictionary
ACCENT_OPTIONS = {
    "🇺🇸 US English": {"tld": "com", "lang": "en", "label": "American English"},
    "🇬🇧 UK English": {"tld": "co.uk", "lang": "en", "label": "British English"},
    "🇦🇺 Australian English": {"tld": "com.au", "lang": "en", "label": "Australian English"},
    "🇮🇳 Indian English": {"tld": "co.in", "lang": "en", "label": "Indian English"},
    "🇨🇦 Canadian English": {"tld": "ca", "lang": "en", "label": "Canadian English"},
    "🇿🇦 South African English": {"tld": "co.za", "lang": "en", "label": "South African English"},
    "🇪🇸 Spanish": {"tld": "es", "lang": "es", "label": "Spanish"},
    "🇫🇷 French": {"tld": "fr", "lang": "fr", "label": "French"},
    "🇩🇪 German": {"tld": "de", "lang": "de", "label": "German"},
    "🇮🇹 Italian": {"tld": "it", "lang": "it", "label": "Italian"},
    "🇵🇹 Portuguese": {"tld": "com.br", "lang": "pt", "label": "Portuguese"},
    "🇳🇱 Dutch": {"tld": "nl", "lang": "nl", "label": "Dutch"},
    "🇷🇺 Russian": {"tld": "ru", "lang": "ru", "label": "Russian"},
    "🇯🇵 Japanese": {"tld": "jp", "lang": "ja", "label": "Japanese"},
    "🇨🇳 Chinese": {"tld": "com", "lang": "zh", "label": "Chinese"},
    "🇰🇷 Korean": {"tld": "co.kr", "lang": "ko", "label": "Korean"}
}

# Main input section
with st.form("text_input_form"):
    text_input = st.text_area(
        "Enter text to spell out:",
        placeholder="Type your text here...",
        height=100,
        help="The text will be spelled out character by character"
    )

    # Two columns for settings
    col1, col2 = st.columns(2)

    with col1:
        # Accent selection dropdown
        accent_key = st.selectbox(
            "🎭 Select Accent:",
            options=list(ACCENT_OPTIONS.keys()),
            index=0,
            help="Choose the accent and language for the voice"
        )

        # Display accent description
        accent_info = ACCENT_OPTIONS[accent_key]
        st.caption(f"*{accent_info['label']}*")

    with col2:
        # Speed control slider
        speed = st.slider(
            "⚡ Speech Speed:",
            min_value=0.5,
            max_value=2.0,
            value=1.0,
            step=0.1,
            help="Adjust the speech speed (0.5 = slower, 2.0 = faster)"
        )

    # Voice gender options
    voice_gender = st.radio(
        "👤 Voice Gender:",
        ["Female", "Male", "Default"],
        horizontal=True,
        help="Voice gender preference (may vary by accent)"
    )

    # Submit button
    submit_button = st.form_submit_button("✨ Generate Spelled Audio")

# Function to generate audio
#
def convert_bracketed_words(text):

    def hyphenate_word(match):
        word = match.group(1)  # Get the word inside brackets
        return '-'.join(word)  # Convert to hyphenated format

    # Use regex to find words in square brackets and replace them
    result = re.sub(r'\[(\w+)\]', hyphenate_word, text)
    return result
def generate_audio(text, speed_factor, accent_key, voice_gender):
    """Generate spelled audio from text with selected accent"""
    if not text.strip():
        return None, None

    try:
        # Spell out the text
        spelled_text = convert_bracketed_words(text)
        print(spelled_text)
        # Adjust speed
        is_slow = speed_factor < 0.8

        # Get accent parameters
        accent_params = ACCENT_OPTIONS[accent_key]

        # Create TTS with selected accent
        tts = gTTS(
            text=spelled_text,
            lang=accent_params["lang"],
            tld=accent_params["tld"],
            slow=is_slow
        )

        # Save to bytes buffer
        audio_buffer = io.BytesIO()
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)

        # Generate filename with timestamp and accent
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        accent_name = accent_key.replace(" ", "_").replace("🇺🇸", "US").replace("🇬🇧", "UK")
        filename = f"spelled_{accent_name}_{timestamp}.mp3"

        return audio_buffer, filename, accent_params["label"]

    except Exception as e:
        st.error(f"Error generating audio: {e}")
        return None, None, None

# Process form submission
if submit_button:
    if text_input.strip():
        with st.spinner("🎵 Generating spelled audio..."):
            audio_buffer, filename, accent_label = generate_audio(
                text_input, speed, accent_key, voice_gender
            )

            if audio_buffer:
                st.session_state.audio_bytes = audio_buffer
                st.session_state.filename = filename
                st.session_state.accent_label = accent_label
                st.success("✅ Audio generated successfully!")

                # Display the spelled text and accent info
                spelled_text = " ".join([char for char in text_input.replace(" ", " space ")])

                st.info(f"**Accent:** {accent_label}")
                st.info(f"**Spelled text:** {spelled_text}")

                # Auto-play the audio
                audio_bytes = st.session_state.audio_bytes.getvalue()
                st.audio(audio_bytes, format='audio/mp3')
            else:
                st.error("Failed to generate audio. Please try again.")
    else:
        st.warning("⚠️ Please enter some text first!")

# Download section
if st.session_state.audio_bytes:
    st.markdown("---")
    st.markdown("### 📥 Download Your Audio")

    # Display accent info
    if hasattr(st.session_state, 'accent_label'):
        st.write(f"**Accent:** {st.session_state.accent_label}")

    # Create download button
    audio_bytes = st.session_state.audio_bytes.getvalue()
    b64 = base64.b64encode(audio_bytes).decode()
    href = f'<a href="data:audio/mp3;base64,{b64}" download="{st.session_state.filename}" class="download-button">⬇️ Download MP3 File</a>'

    st.markdown(href, unsafe_allow_html=True)

    # Additional options
    col1, col2 = st.columns(2)

    with col1:
        if st.button("🔄 Generate Again"):
            st.session_state.audio_bytes = None
            st.session_state.filename = None
            st.rerun()

    with col2:
        if st.button("🗑️ Clear All"):
            st.session_state.audio_bytes = None
            st.session_state.filename = None
            text_input = ""
            st.rerun()

# Sidebar with instructions and accent guide
with st.sidebar:
    st.markdown("### 📋 Instructions")
    st.markdown("""
    1. **Enter text** in the input box
    2. **Choose accent** from dropdown
    3. **Adjust speed** using the slider
    4. **Select voice gender**
    5. Click **✨ Generate Spelled Audio**
    6. **Listen** to the preview
    7. **Download** your MP3 file
    """)

    st.markdown("### 🌍 Accent Guide")
    st.markdown("""
    **English Accents:**
    - 🇺🇸 US: Clear American English
    - 🇬🇧 UK: British English
    - 🇦🇺 AU: Australian English
    - 🇮🇳 IN: Indian English
    - 🇨🇦 CA: Canadian English
    - 🇿🇦 ZA: South African English

    **Other Languages:**
    - Choose language for authentic pronunciation
    """)

    st.markdown("### ⚡ Tips")
    st.markdown("""
    - Slower speed = clearer pronunciation
    - Different accents have unique character sounds
    - Keep text under 100 characters for best results
    """)

    st.markdown("---")
    st.markdown("### 🎯 Examples")
    st.markdown("""
    Try these with different accents:
    - `Hello World`
    - `Python 3.11`
    - `ABC 123`
    - `Bonjour`
    - `Hola`
    """)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666;'>"
    "Made with ❤️ using Streamlit & gTTS | 🌍 Multiple Accents Supported"
    "</div>",
    unsafe_allow_html=True
)
