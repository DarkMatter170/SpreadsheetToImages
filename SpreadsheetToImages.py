import csv
import os
from PIL import Image, ImageDraw, ImageFont

# CONFIGURATION
# ---------------------------------------------------------
INPUT_CSV = "data.csv"       
OUTPUT_FOLDER = "output"

WIDTH = 750
HEIGHT = 1050

MARGIN_LEFT = 50   
MARGIN_TOP = 50
MARGIN_BOTTOM = 50
BG_COLOR = "white"
TEXT_COLOR = "black"


LINE_PADDING = 10
LINE_WIDTH = 3

# CREATE OUTPUT FOLDER AUTOMATICALLY
# This ensures the folder exists. If not, it creates it.
if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

# ---------------------------------------------------------
def draw_text_with_line(draw, x, y, text, font, anchor_type, line_side):
    if not text.strip():
        return # Do nothing if empty

    # Get the "Bounding Box" (The invisible box around the text)
    # Returns (left, top, right, bottom)
    bbox = draw.textbbox((x, y), text, font=font, anchor=anchor_type, align="left")
    
    draw.text((x, y), text, font=font, fill=TEXT_COLOR, anchor=anchor_type, align="left")

    if line_side == "below":
        line_y = bbox[3] + LINE_PADDING
    elif line_side == "above":
        line_y = bbox[1] - LINE_PADDING
    draw.line([(MARGIN_LEFT, line_y), (WIDTH-MARGIN_LEFT, line_y)], fill=TEXT_COLOR, width=LINE_WIDTH)
    return line_y + LINE_PADDING



def create_image(filename, name, typeline, cost, burn, effects, power, toughness):
    try:
        try:
            font = ImageFont.truetype("arial.ttf", 20) 
        except IOError:
            font = ImageFont.load_default()

        img = Image.new('RGB', (WIDTH, HEIGHT), color=BG_COLOR)
        draw = ImageDraw.Draw(img)

        if burn:
            costburn =  cost + " | " + burn
        else:
            costburn = "| " + cost

        powertoughness = power + " | " + toughness

        nextStep = draw_text_with_line(draw, MARGIN_LEFT, MARGIN_TOP, name, font, "la", "below") + 20
        draw.text((WIDTH - MARGIN_LEFT, MARGIN_TOP), costburn, font=font, fill=TEXT_COLOR, anchor="ra")
        draw_text_with_line(draw, MARGIN_LEFT, nextStep, typeline, font, "lm", "below")
        #draw.line([(MARGIN_LEFT, HEIGHT*0.4), (WIDTH-MARGIN_LEFT, HEIGHT*0.4)], fill=TEXT_COLOR, width=LINE_WIDTH)
        draw_text_with_line(draw, MARGIN_LEFT, HEIGHT*0.5, effects, font, "lm", "above")
        if power or toughness:
            draw_text_with_line(draw, MARGIN_LEFT, HEIGHT - MARGIN_BOTTOM, powertoughness, font, "ld", "above")

        # Save into the output folder
        save_path = os.path.join(OUTPUT_FOLDER, f"{filename}.jpg")
        img.save(save_path)
        print(f"Success: {save_path}")
        
    except Exception as e:
        print(f"Error creating {filename}: {e}")

# READ CSV
print("Starting...")
try:
    with open(INPUT_CSV, newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        
        for row in reader:
            if len(row) >= 4:
                create_image(row[0],row[0], row[1], row[2], row[3], row[4], row[5], row[6])
            else:
                print("Skipping a row: Not enough data (columns)")

    print("All done! Check the 'output' folder.")

except FileNotFoundError:
    print("ERROR: Could not find 'data.csv'.")
    print("Make sure 'data.csv' is in the same folder as this script.")
