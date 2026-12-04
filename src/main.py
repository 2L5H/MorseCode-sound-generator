import winsound

from morse_translator import MorseTranslator
from sound_generator import SoundGenerator


def main():
    translator = MorseTranslator()
    generator = SoundGenerator()

    text = input("Enter text to be translated: ")
    morse_text = translator.translate(text)
    print(f"Morse text: {morse_text}")

    output_path = "result.wav"
    generator.generate_wav(morse_text, output_path)

    print("Playing audio...")
    winsound.PlaySound(output_path, winsound.SND_FILENAME)
    print("Done")


if __name__ == "__main__":
    main()
