import base64
from io import BytesIO
from PIL import Image

def prepare_image(image_bytes):
    image = Image.open(BytesIO(image_bytes))

    if image.format not in ["JPEG", "PNG", "WEBP"]:
        raise ValueError("Only JPEG, PNG and WEBP images are supported")

    image.thumbnail((1024,1024))

    if image.mode not in("RGB","L"):
        image = image.convert("RGB")

    buffer = BytesIO()
    image.save(buffer, format="JPEG")

    encoded_image = base64.b64encode(
        buffer.getvalue()
    
    ).decode("utf-8")

    return{
        "image": encoded_image,
        "mime_type": "image/jpeg",
        "width": image.width,
        "height": image.height
        
    }