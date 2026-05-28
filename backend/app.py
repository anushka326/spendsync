from flask import Flask, render_template
from flask_cors import CORS
from family_routes import family_routes

# tell Flask where frontend files are
app = Flask(__name__, template_folder="../frontend", static_folder="../frontend")

CORS(app)

# register backend APIs
app.register_blueprint(family_routes)

# pages
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/create-family")
def create_family():
    return render_template("create_family.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

if __name__ == "__main__":
    app.run(debug=True)