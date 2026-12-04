import numpy as np
from scipy.io import wavfile

class SoundGenerator:
    def __init__(self, sample_rate: int = 44100, frequancy: int = 600, unit_duration: float = 0.1):
        self.sample_rate = sample_rate
        self.frequancy = frequancy
        self.unit_duration = unit_duration
        self.symbols = {
            ".": self._dot,
            '-': self._dash,
            " ": self._letter_gap,
            "/": self._word_gap
        }


    def generate_wav(self, morse_code: str, output_path: str):
        morse_code = morse_code.strip()
        chunks: list[np.ndarray] = []

        if not morse_code:
            raise ValueError("Morse code input cannot be empty.")
        for char in morse_code:
            if char not in self.symbols:
                raise ValueError(f"Invalid symbol: {char}")
            chunks.append(self.symbols.get(char)())

        audio = np.concatenate(chunks)
        audio_int16 = (audio * 32767).astype(np.int16)
        wavfile.write(output_path, self.sample_rate, audio_int16)


    def _generate_sound(self, duration:float) -> np.ndarray:
        t = np.linspace(0,duration, int(self.sample_rate * duration), endpoint = False)
        return np.sin(2 * np.pi * self.frequancy * t)


    def _generate_silence(self, duration:float) -> np.ndarray:
        return  np.zeros(int(self.sample_rate * duration))


    def _dot(self) -> np.ndarray:
        return np.concatenate([
            self._generate_sound(self.unit_duration),
            self._generate_silence(self.unit_duration)
        ])


    def _dash(self) -> np.ndarray:
        return np.concatenate([
            self._generate_sound(3 * self.unit_duration),
            self._generate_silence(self.unit_duration)
        ])


    def _letter_gap(self) -> np.ndarray:
        return self._generate_silence(2 * self.unit_duration)


    def _word_gap(self) -> np.ndarray:
        return self._generate_silence(2 * self.unit_duration)

