from PIL import Image, ImageDraw

def create_rounded_rectangle(width, height, radius, color, border_color, border_width):
    """Creates an image of a rounded rectangle with a border."""
    # Create a transparent image
    image = Image.new("RGBA", (width, height), (255, 255, 255, 0))
    draw = ImageDraw.Draw(image)

    # Draw the border
    draw.rounded_rectangle(
        (0, 0, width, height),
        radius,
        fill=border_color
    )

    # Draw the inner rectangle
    draw.rounded_rectangle(
        (border_width, border_width, width - border_width, height - border_width),
        radius - border_width if radius > border_width else 0,
        fill=color
    )
    return image

if __name__ == "__main__":
    # Image settings
    width, height, radius = 100, 100, 20
    border_width = 4
    border_color = "#444444"

    # Pastel colors
    pastel_colors = {
        "num": "#C1FFC1",      # Light Mint Green
        "op": "#FFDAB9",       # Peach
        "clear": "#FFB6C1",    # Light Pink
        "equal": "#87CEFA",    # Light Sky Blue
        "num_pressed": "#ADFFAD",
        "op_pressed": "#FFE4C4",
        "clear_pressed": "#FFC0CB",
        "equal_pressed": "#ADD8E6",
    }

    for name, color in pastel_colors.items():
        img = create_rounded_rectangle(width, height, radius, color, border_color, border_width)
        img.save(f"button_{name}.png")
        print(f"Created button_{name}.png")