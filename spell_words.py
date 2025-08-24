import argparse
import os
import subprocess
from gtts import gTTS

def spell_and_speak_gtts(text, output_file="output.mp3", language='en'):
    """
    Spell out words using gTTS (online - requires internet)
    """
    try:
        # Spell out the text
        spelled_text = " ".join([f"{char}" for char in text.replace(" ", " space ")])

        # Create gTTS object
        tts = gTTS(text=spelled_text, lang=language, slow=False)

        # Save to file
        tts.save(output_file)

        print(f"Audio saved to {output_file}")
        return True

    except Exception as e:
        print(f"Error with gTTS: {e}")
        return False

def spell_and_speak_festival(text, output_file="output.mp3"):
    """
    Spell out words using festival (offline - available on Arch Linux)
    """
    try:
        # Spell out the text
        spelled_text = " ".join([f"{char}" for char in text.replace(" ", " space ")])

        # Create a temporary text file
        temp_file = "/tmp/speech_text.txt"
        with open(temp_file, 'w') as f:
            f.write(spelled_text)

        # Use festival to generate speech and convert to mp3
        # First generate raw audio, then convert to mp3
        raw_file = "/tmp/speech.raw"

        # Generate audio with festival
        cmd = f'text2wave {temp_file} -o {raw_file} -mode singing'
        subprocess.run(cmd, shell=True, check=True)

        # Convert to mp3 (if ffmpeg is available)
        if os.path.exists(raw_file):
            cmd = f'ffmpeg -i {raw_file} -codec:a libmp3lame -qscale:a 2 {output_file} -y'
            subprocess.run(cmd, shell=True, check=True)
            print(f"Audio saved to {output_file}")
            return True
        else:
            print("Failed to generate audio with festival")
            return False

    except Exception as e:
        print(f"Error with festival: {e}")
        return False

def spell_and_speak_espeak(text, output_file="output.mp3"):
    """
    Spell out words using espeak directly (offline)
    """
    try:
        # Spell out the text
        spelled_text = " ".join([f"{char}" for char in text.replace(" ", " space ")])

        # Use espeak to generate mp3
        cmd = f'espeak -v en "{spelled_text}" --stdout | ffmpeg -i - -codec:a libmp3lame -qscale:a 2 {output_file} -y'
        subprocess.run(cmd, shell=True, check=True)

        print(f"Audio saved to {output_file}")
        return True

    except Exception as e:
        print(f"Error with espeak: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description='Spell out words and save as MP3')
    parser.add_argument('text', nargs='?', help='Text to spell out')
    parser.add_argument('--output', '-o', default='output.mp3', help='Output MP3 filename')
    parser.add_argument('--online', action='store_true', help='Use online gTTS (requires internet)')
    parser.add_argument('--method', '-m', choices=['gtts', 'espeak', 'festival'],
                       default='espeak', help='TTS method to use')
    parser.add_argument('--language', '-l', default='en', help='Language code for gTTS')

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
    spelled_text = " ".join([f"{char}" for char in text.replace(" ", " space ")])
    print(f"Spelled out: {spelled_text}")

    # Choose the appropriate method
    success = False
    if args.online or args.method == 'gtts':
        success = spell_and_speak_gtts(text, args.output, args.language)
    elif args.method == 'espeak':
        success = spell_and_speak_espeak(text, args.output)
    elif args.method == 'festival':
        success = spell_and_speak_festival(text, args.output)

    if success:
        print(f"Success! Audio file created: {args.output}")
    else:
        print("Failed to create audio file")

if __name__ == "__main__":
    main()
