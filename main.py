import os
from flask import Flask, render_template
from config import DevelopmentConfig, ProductionConfig
from routes.movies import movies_bp
from routes.characters import characters_bp
from routes.quotes import quotes_bp
from routes.books import books_bp


app = Flask(__name__)
env = os.getenv("FLASK_ENV", "development")

if env == "development":
    app.config.from_object(DevelopmentConfig)
else:
    app.config.from_object(ProductionConfig)

app.register_blueprint(movies_bp)
app.register_blueprint(characters_bp)
app.register_blueprint(quotes_bp)
app.register_blueprint(books_bp)


@app.route('/')
def home():
    return render_template("home.html")



if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
