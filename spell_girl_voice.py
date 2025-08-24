from gtts import gTTS
import argparse

def spell_with_female_voice():
    parser = argparse.ArgumentParser(description='Spell text with female US voice')
    parser.add_argument('text', nargs='?', help='Text to spell out')
    parser.add_argument('--output', '-o', default='spelled_output.mp3', help='Output filename')
    parser.add_argument('--slow', action='store_true', help='Slower speech')
    parser.add_argument('--lang', default='en', help='Language code')
    parser.add_argument('--tld', default='com', help='Top-level domain for accent (com=US, co.uk=UK, etc)')

    args = parser.parse_args()

    # Get input text
    if args.text:
        text = args.text
    else:
        text = input("Enter the text to spell out: ")

    if not text.strip():
        print("No text provided!")
        return

    # Spell out the text
    spelled_text = " ".join([char for char in text.replace(" ", " space ")])
    print(f"Spelling: {spelled_text}")

    # Create female US voice
    try:
        tts = gTTS(
            text=spelled_text,
            lang=args.lang,
            tld=args.tld,  # 'com' for US English, gives more natural female voice
            slow=args.slow
        )

        tts.save(args.output)
        print(f"✅ Saved to {args.output}")
        print("🎵 Using female US English voice")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    spell_with_female_voice()
