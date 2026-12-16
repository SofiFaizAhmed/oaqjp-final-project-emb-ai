"""Flask web application for detecting emotions in customer feedback."""

from flask import Flask, render_template, request
from EmotionDetection import emotion_detector


app = Flask(__name__)


@app.route("/emotionDetector")
def emotion_detect():
    """Analyze user input and return the detected emotion scores."""
    text_to_analyze = request.args.get("textToAnalyze", "").strip()

    result = emotion_detector(text_to_analyze)

    dominant_emotion = result["dominant_emotion"]

    if dominant_emotion is None:
        return "Invalid text! Please try again!"

    anger = result["anger"]
    disgust = result["disgust"]
    fear = result["fear"]
    joy = result["joy"]
    sadness = result["sadness"]

    return (
        "For the given statement, the system response is "
        f"'anger': {anger}, 'disgust': {disgust}, "
        f"'fear': {fear}, 'joy': {joy} and "
        f"'sadness': {sadness}. "
        f"The dominant emotion is <b>{dominant_emotion}</b>."
    )


@app.route("/")
def render_index_page():
    """Render the emotion detection application homepage."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
