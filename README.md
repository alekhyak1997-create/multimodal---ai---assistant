# Multimodal AI Assistant

A local AI application that analyzes images, audio, and videos using
open-source AI models.

## Features

- Image captioning using BLIP.
- Speech transcription using Faster-Whisper.
- Video frame extraction using OpenCV.
- Automatic frame captioning.
- Video summary generation from extracted frame captions.
- FastAPI backend.
- Streamlit user interface.

## Technologies

- Python 3.11
- FastAPI
- Streamlit
- PyTorch
- Hugging Face Transformers
- BLIP
- Faster-Whisper
- OpenCV


## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd multimodal_ai_assistant


## Running the Application

Start the FastAPI backend:

```bash
python -m uvicorn app:app --reload

## Limitations

- Models run locally on CPU and may be slow.
- Video summaries are generated from sampled frame captions.
- Video analysis currently samples one frame every 30 frames.
- Speech recognition supports English and other languages supported by Whisper.
- No cloud API key is required.

## Future Improvements

- Add a conversational question-answering interface.
- Improve video understanding with temporal analysis.
- Add support for more audio and video formats.
- Add automated unit and integration tests.

## Application Screenshot

![Multimodal AI Assistant](screenshots/streamlit-demo.webp)