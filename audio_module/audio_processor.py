from pathlib import Path
from faster_whisper import WhisperModel

model = WhisperModel(
    "models/faster-whisper-tiny",
    device="cpu",
    compute_type="int8"
)

def validate_audio(audio_bytes, filename):
    from pathlib import Path

    extension = Path(filename).suffix.lower()

    if extension not in [".mp3", ".wav", ".m4a"]:
        raise ValueError("Unsupported audio format")

    if not audio_bytes:
        raise ValueError("Audio file is empty")

    return {
        "filename": filename,
        "size": len(audio_bytes),
        "format": extension
    }


def transcribe_audio(audio_path):
    segments, info = model.transcribe(audio_path)

    text = " ".join(
        segment.text for segment in segments
    )

    return text.strip()
    if extension not in allowed_formats:
        raise ValueError("Unsupported audio format")

    if not audio_bytes:
        raise ValueError("Audio file is empty")

    return {
        "filename": filename,
        "size": len(audio_bytes),
        "format": extension
    }