"Flask web server for emotion detection."

from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask(__name__)

@app.route("/emotionDetector")
def emotion_detection():
    "Analyze the requested text and return the formatted result."
    text_to_analyze = request.args.get("textToAnalyze")
    result = emotion_detector(text_to_analyze)
    if result["dominant_emotion"] is None:
        return "Invalid text! Please try again."
    response = f"For the given statement, the system response is 'anger': {result['anger']}, "
    response += f"'disgust': {result['disgust']}, 'fear': {result['fear']}, "
    response += f"'joy': {result['joy']} and 'sadness': {result['sadness']}. "
    response += f"The dominant emotion is {result['dominant_emotion']}."
    return response

@app.route("/")
def render_index_page():
    "Render the application's main page."
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
