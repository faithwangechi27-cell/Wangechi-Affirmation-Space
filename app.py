from flask import Flask, render_template

# Create our first flask application
app = Flask(__name__)

# Create our home page
@app.route("/")
def home():
    return render_template("index.html")

# Run our website
if __name__ == "__main__":
    app.run(debug=True)