import cv2
import os
from image_module.ai_image_caption import analyze_image


def extract_frames(video_path, output_folder="uploads/frames"):
    os.makedirs(output_folder, exist_ok=True)

    video = cv2.VideoCapture(video_path)

    if not video.isOpened():
        raise ValueError("Unable to open video")

    frames = []
    count = 0

    while True:
        success, frame = video.read()

        if not success:
            break

        if count % 30 == 0:
            filename = f"{output_folder}/frame_{count}.jpg"
            cv2.imwrite(filename, frame)

            caption = analyze_image(filename)

            frames.append({
                "frame": count,
                "caption": caption
            })

        count += 1

    video.release()

    return frames
def summarize_video(frames):
    if not frames:
        return "No frames found."

    summary = " ".join(
        frame["caption"] for frame in frames
    )

    return "Video summary: " + summary