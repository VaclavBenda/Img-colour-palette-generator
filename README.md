# IMG-COLOUR-PALETTE-GENERATOR

A Flask web application that analyzes an uploaded image and extracts the most common colors from it (1–20 colors).

---

## Overview

- This project is a Flask web application that analyzes an uploaded image and extracts the most common colors from it.
- Users can upload their own image and choose how many colors they want to display (from 1 to 20).
- The application processes the image using the Pillow library, reduces the color palette, and calculates the percentage of each dominant color.
- The results are displayed in a table with a color preview, HEX code, and the percentage of the image covered by each color.

---

## Preview

<img src="assets/preview.png" width="800" alt="preview picture">

---

## Features

- Upload an image
- Extract dominant colors from the image
- Display color preview, HEX code, and percentage
- Choose how many colors to display (1–20)
- Basic error handling for:
    - invalid file uploads
    - non-image files
    - invalid number input

---

## Tech Stack
- Python
- Flask
- Pillow
- HTML
- Bootstrap

---

## Project Structure
```
img-colour-palette-generator
│
├── assets/
│   └── preview.png
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── static/
│   └── uploads/
│       └── image.png
│
└── templates/
    └── index.html
```



---

## What I Practiced

- Working with the Pillow library for image processing
- Handling file uploads in Flask
- Basic input validation and error handling
- Rendering dynamic data using Flask templates (Jinja)

---

## How to Run

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `python main.py`
4. Open your browser and go to: `http://127.0.0.1:5000`

---

## Future Improvements

- Merge very similar colors to produce more accurate palettes
- Allow users to download the generated color palette
- Display RGB values alongside HEX codes
- Add drag-and-drop image upload
- Improve the color extraction algorithm for higher accuracy

---

## Image Credit

The preview image used in this project is from  
[Unsplash](https://unsplash.com/photos/fallen-pink-cherry-blossoms-cover-the-ground-w4RC-FyLxK8).