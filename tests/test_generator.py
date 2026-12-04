import pytest
from scipy.io import wavfile

from sound_generator import SoundGenerator


def test_creates_valid_audio_file(tmp_path):
    generator = SoundGenerator()
    output_file = tmp_path / "test.wav"
    generator.generate_wav("... --- ...", output_file)

    assert output_file.exists()
    sample_rate, data = wavfile.read(str(output_file))
    assert sample_rate == 44100
    assert len(data) > 0


def test_generate_wav_exact_sample_count(tmp_path):
    """
    With unit_duration=0.1 and sample_rate=44100:
    0.85s wakeup buffer = 37485 samples
    "." = 0.1s tone + 0.1s silence = 8820 samples
    Total = 46305 samples
    """
    generator = SoundGenerator(sample_rate=44100, unit_duration=0.1)
    output_file = tmp_path / "dot.wav"

    generator.generate_wav(".", str(output_file))

    _, data = wavfile.read(str(output_file))
    assert len(data) == 46305


@pytest.mark.parametrize("bad_input", ["", "   ", "abc", "...#..."])
def test_reject_invalid_inputs(tmp_path, bad_input):
    generator = SoundGenerator()
    output_file = tmp_path / "invalid.wav"

    with pytest.raises(ValueError):
        generator.generate_wav(bad_input, str(output_file))
