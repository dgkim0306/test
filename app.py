from flask import Flask
from routes.main_routes import main_routes
from routes.pta_routes import pta_routes
from routes.srt_sdt_routes import srt_sdt_routes

app = Flask(__name__)

app.register_blueprint(main_routes)
app.register_blueprint(pta_routes)
app.register_blueprint(srt_sdt_routes)

if __name__ == '__main__':
    app.run(debug=True)