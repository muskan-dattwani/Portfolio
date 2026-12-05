
from flask import Flask, render_template

app = Flask(__name__)

# ==========================================
# HOME PAGE
# ==========================================
@app.route("/")
@app.route("/home")
def home():
    return render_template("index.html")


# ==========================================
# ABOUT PAGE (Future use)
# ==========================================

@app.route("/about")
def about():
    return render_template("index.html")


# ==========================================
# PROJECTS PAGE (Future use)
# ==========================================

@app.route("/projects")
def projects():
    return render_template("index.html")


# ==========================================
# CONTACT PAGE (Future use)
# ==========================================

@app.route("/contact")
def contact():
    return render_template("index.html")


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )
