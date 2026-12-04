import numpy as np
from scipy.io import wavfile


class SoundGenerator:
    def __init__(
        self, sample_rate: int = 44100, frequancy: int = 600, unit_duration: float = 0.1
    ):
        self._sample_rate = sample_rate
        self._frequancy = frequancy
        self._unit_duration = unit_duration
        self._symbols = {
            ".": self._dot,
            "-": self._dash,
            " ": self._letter_gap,
            "/": self._word_gap,
        }

    def generate_wav(self, morse_code: str, output_path: str):
        morse_code = morse_code.strip()
        chunks: list[np.ndarray] = [self._generate_wakeup_buffer(0.85)]

        if not morse_code:
            raise ValueError("Morse code input cannot be empty.")
        for char in morse_code:
            if char not in self._symbols:
                raise ValueError(f"Invalid symbol: {char}")
            chunks.append(self._symbols[char]())

        audio = np.concatenate(chunks)
        audio_int16 = (audio * 32767).astype(np.int16)
        wavfile.write(output_path, self._sample_rate, audio_int16)

    def _generate_sound(self, duration: float) -> np.ndarray:
        t = np.linspace(0, duration, int(self._sample_rate * duration), endpoint=False)
        return np.sin(2 * np.pi * self._frequancy * t)

    def _generate_silence(self, duration: float) -> np.ndarray:
        return np.zeros(int(self._sample_rate * duration))

    def _generate_wakeup_buffer(self, duration: float) -> np.ndarray:
        return 0.002 * self._generate_sound(duration)

    def _dot(self) -> np.ndarray:
        return np.concatenate(
            [
                self._generate_sound(self._unit_duration),
                self._generate_silence(self._unit_duration),
            ]
        )

    def _dash(self) -> np.ndarray:
        return np.concatenate(
            [
                self._generate_sound(3 * self._unit_duration),
                self._generate_silence(self._unit_duration),
            ]
        )

    def _letter_gap(self) -> np.ndarray:
        return self._generate_silence(2 * self._unit_duration)

    def _word_gap(self) -> np.ndarray:
        return self._generate_silence(2 * self._unit_duration)
