from flask import Flask, render_template
import os

# app = Flask(__name__)  # Flask 앱 생성
# static_folder="public/static"로 변경하여 정적 파일 경로를 지정 - 배포
app = Flask(__name__, static_folder="public/static", static_url_path="/static")

# 홈 페이지: templates/index.html 표시
@app.route("/")
def home():
    return render_template("index.html")

# 갤러리 페이지: static/photos 폴더의 사진 목록을 템플릿에 전달
@app.route("/gallery")
def gallery():
    photos_dir = os.path.join(app.static_folder, "photos")  # 사진 폴더 경로
    photos = [
        f"photos/{name}"  # static 기준 상대 경로 (url_for('static', ...)에 사용)
        for name in os.listdir(photos_dir)
    ]
    return render_template("gallery.html", photos=photos)

if __name__ == "__main__":
    app.run(debug=True)  # 디버그 모드: 코드·템플릿 수정 시 자동 반영
