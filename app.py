from flask import Flask, render_template
from models import initialize_database
from routes import blueprints
from services.statistics_by_age import get_age_genre_data

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)

# ホームページのルート
@app.route('/')
def index():
    age_genre_data = get_age_genre_data()

    return render_template('index.html', age_genre_data=age_genre_data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
