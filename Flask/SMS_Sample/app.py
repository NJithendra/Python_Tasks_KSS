
from flask import Flask, render_template

# Create Flask application
app = Flask(__name__)

# Display Student Management System
@app.route("/")
def index():
    return render_template("index.html")

# Run Flask application
if __name__ == "__main__":
    app.run(port=5001, debug=True)
