from flask import Flask, render_template, request, send_file
import re
import requests
import os

app = Flask(__name__)


def extract_video_id(url):
    patterns = [
        r"youtube\.com/watch\?v=([^&]+)",
        r"youtu\.be/([^?]+)",
        r"youtube\.com/shorts/([^?]+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, url)

        if match:
            return match.group(1)

    return None


@app.route("/", methods=["GET", "POST"])
def home():

    thumbnail_url = None
    error = None
    video_id = None

    if request.method == "POST":

        youtube_url = request.form["youtube_url"]

        video_id = extract_video_id(youtube_url)

        if video_id:
            thumbnail_url = (
                f"https://img.youtube.com/"
                f"vi/{video_id}/maxresdefault.jpg"
            )
        else:
            error = "Invalid YouTube URL"

    return render_template(
        "index.html",
        thumbnail_url=thumbnail_url,
        error=error,
        video_id=video_id
    )


@app.route("/download/<video_id>")
def download_thumbnail(video_id):

    image_url = (
        f"https://img.youtube.com/"
        f"vi/{video_id}/maxresdefault.jpg"
    )

    response = requests.get(image_url)

    filename = f"{video_id}_thumbnail.jpg"

    with open(filename, "wb") as file:
        file.write(response.content)

    return send_file(
        filename,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=True)