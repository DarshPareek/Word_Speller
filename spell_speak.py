import argparse
from gtts import gTTS
import tempfile
import os

def spell_and_speak_gtts(text, output_file="output.mp3", voice_type='female'):
    """
    Spell out words using gTTS with female US English voice
    """
    try:
        # Spell out the text
        spelled_text = " ".join([f"{char}" for char in text.replace(" ", " space ")])

        print(f"Spelling out: {spelled_text}")

        # Create gTTS object with female US English voice
        tts = gTTS(
            text=spelled_text,
            lang='en',
            slow=False,
            tld='com'  # Use US English domain for American accent
        )

        # Save to file
        tts.save(output_file)

        print(f"Audio saved to {output_file}")
        return True

    except Exception as e:
        print(f"Error with gTTS: {e}")
        return False

def get_female_voice_parameters():
    """
    Return parameters for a more feminine voice
    """
    return {
        'lang': 'en',
        'tld': 'com',  # US English
        'slow': False
    }

def main():
    parser = argparse.ArgumentParser(description='Spell out words with female US voice and save as MP3')
    parser.add_argument('text', nargs='?', help='Text to spell out')
    parser.add_argument('--output', '-o', default='output.mp3', help='Output MP3 filename')
    parser.add_argument('--slow', '-s', action='store_true', help='Use slower speech')

    args = parser.parse_args()

    # Get text from argument or user input
    if args.text:
        text = args.text
    else:
        text = input("Enter the text you want to spell out: ")

    if not text.strip():
        print("No text provided!")
        return

    print(f"Original text: {text}")

    # Use gTTS with female US voice
    success = spell_and_speak_gtts(
        text,
        args.output,
        voice_type='female'
    )

    if success:
        print(f"Success! Audio file with female US voice created: {args.output}")

        # Play the audio if possible
        try:
            play_audio = input("Would you like to play the audio? (y/n): ").lower()
            if play_audio in ['y', 'yes']:
                os.system(f"mpv {args.output} 2>/dev/null || vlc {args.output} 2>/dev/null || play {args.output} 2>/dev/null")
        except:
            pass
    else:
        print("Failed to create audio file")

if __name__ == "__main__":
    main()
