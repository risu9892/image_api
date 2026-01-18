from fastapi import FastAPI, Response
from PIL import Image, ImageDraw, ImageFont
import io

app = FastAPI()

WIDTH, HEIGHT = 900, 300
BG_COLOR = (255, 255, 255)
TEXT_COLOR = (30, 30, 30)
ACCENT_COLOR = (220, 20, 60)

@app.get("/generate-image")
def generate_image(
    project: str = "DiceDB/dice",
    description: str = "Fast, reactive, in-memory database",
    stars: int = 11000,
    forks: int = 1000,
    contributors: int = 224
):
    # Create image
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Load fonts (fallback safe)
    try:
        title_font = ImageFont.truetype("arial.ttf", 42)
        text_font = ImageFont.truetype("arial.ttf", 22)
    except:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()

    # Draw title
    draw.text((40, 40), project, fill=TEXT_COLOR, font=title_font)

    # Draw description
    draw.text((40, 100), description, fill=(80, 80, 80), font=text_font)

    # Draw stats
    stats_y = 160
    draw.text((40, stats_y), f"⭐ Stars: {stars}", fill=ACCENT_COLOR, font=text_font)
    draw.text((220, stats_y), f"🍴 Forks: {forks}", fill=ACCENT_COLOR, font=text_font)
    draw.text((380, stats_y), f"👥 Contributors: {contributors}", fill=ACCENT_COLOR, font=text_font)

    # Optional logo
    try:
        logo = Image.open("assets/dice.png").resize((90, 90))
        img.paste(logo, (760, 40), logo.convert("RGBA"))
    except:
        pass

    # Convert to bytes
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)

    return Response(content=buffer.getvalue(), media_type="image/png")
