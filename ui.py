import streamlit as st
import requests

st.title("Multimodal AI Assistant")
st.write("Upload an image, audio, or video file.")

API = "http://127.0.0.1:8000"

choice = st.selectbox(
    "Choose file type",
    ["Image", "Audio", "Video"]
)

if choice == "Image":
    file = st.file_uploader("Upload image", type=["jpg", "jpeg", "png", "webp"])
    endpoint = "/analyze-image"

elif choice == "Audio":
    file = st.file_uploader("Upload audio", type=["wav"])
    endpoint = "/upload-audio"

else:
    file = st.file_uploader("Upload video", type=["mp4", "avi", "mov"])
    endpoint = "/analyze-video"


if file and st.button("Upload and Process"):

    try:
       response = requests.post(
          API + endpoint,
          files={"file": (file.name, file.getvalue(), file.type)},
          timeout=300
      )
       response.raise_for_status()

    except requests.RequestException as e:
      st.error(f"Processing failed: {e}")
      st.stop()
    if response.status_code == 200:

        st.success("File processed successfully!")

        data = response.json()

        if choice == "Image":
            st.subheader("AI Image Caption")
            st.write(data["caption"])
            st.write("Image size:", data["width"], "x", data["height"])

        elif choice == "Audio":
            st.subheader("Speech Transcription")
            st.write(data["transcription"])

        else:
           st.subheader("Video Analysis")
           st.subheader("Video Summary")
           st.write(data["summary"])
           st.subheader("Frame Captions")


    for frame in data["frames"]:
        st.write("Frame:", frame["frame"])
        image_path = f"uploads/frames/frame_{frame['frame']}.jpg"
        st.image(image_path,width=400)
        st.write("AI Caption:", frame["caption"])
        st.divider()

    else:
        st.error(f"Error: {response.text}")