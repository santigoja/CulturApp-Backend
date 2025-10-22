from flask import Flask
from app.controllers.event_controller import event_bp

app = Flask(__name__)
app.register_blueprint(event_bp)

@app.route('/')
def home():
    return "✅ API de CulturApp funcionando"

if __name__ == '__main__':
    app.run(debug=True)
