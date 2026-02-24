# utils.py
import random
import string
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
from django.core.cache import cache

def generate_captcha():
    # Generate random text
    letters = string.ascii_uppercase + string.digits
    text = ''.join(random.choice(letters) for i in range(6))

    # Create an image
    image = Image.new('RGB', (150, 50), (255, 255, 255))
    draw = ImageDraw.Draw(image)

    # Load a font
    font = ImageFont.load_default()
    for i in range(6):
        draw.text((25 * i + 10, 10), text[i], font=font, fill=(0, 0, 0))

    # Save the image to a byte buffer
    buffer = BytesIO()
    image.save(buffer, format='PNG')
    buffer.seek(0)

    # Store the CAPTCHA text in cache with a timeout
    cache.set('captcha_text', text, timeout=300)  # 5 minutes

    return buffer
