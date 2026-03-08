from flask import Flask, render_template, request
from PIL import Image


app = Flask(__name__)

IMAGE_PATH = "static/uploads/image.png"
DEFAULT_COLORS = 10


@app.route("/", methods=["GET", "POST"])
def home():
    number = DEFAULT_COLORS

    if request.method == "POST":
        file = request.files.get("image")
        try:
            number = int(request.form.get("number"))

        except ValueError:
            number = DEFAULT_COLORS

        number = max(1, min(number, 20))

        if file and file.filename != "":
            try:
                test_image = Image.open(file)
                test_image.verify()
                file.seek(0)
                file.save(IMAGE_PATH)

            except Exception:
                pass

    image = Image.open(IMAGE_PATH).convert("RGB")
    image = image.resize((300, 300))

    quantized = image.quantize(colors=20, method=Image.MEDIANCUT).convert("RGB")

    colors_dict = {}

    img_pixel_count = quantized.width * quantized.height
    img_colours = quantized.getcolors(img_pixel_count)
    img_colours.sort(reverse=True)

    for count, color in img_colours[:number]:

        r, g, b = color
        hex_code = "#%02x%02x%02x" % (r, g, b)

        color_percentage = round(count / img_pixel_count * 100, 2)
        colors_dict[hex_code] = color_percentage

    return render_template("index.html", colors=colors_dict, number=number)


if __name__ == "__main__":
    app.run()
