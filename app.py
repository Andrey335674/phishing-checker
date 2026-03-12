# app.py
from flask import Flask, request, render_template_string
from phishing_checker import check_url, TRUSTED

app = Flask(__name__)

# HTML-шаблон
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Проверка ссылок на фишинг</title>
    <meta charset="utf-8">
    <style>
        body { font-family: sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; }
        input[type=text] { width: 100%; padding: 12px; font-size: 16px; border: 2px solid #ccc; border-radius: 4px; box-sizing: border-box; }
        button { padding: 12px 24px; font-size: 16px; background-color: #007bff; color: white; border: none; border-radius: 4px; cursor: pointer; margin-top: 10px; }
        .result { margin-top: 30px; padding: 20px; border-radius: 4px; font-weight: bold; }
        .phishing { background-color: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }
        .safe { background-color: #d4edda; color: #155724; border: 1px solid #c3e6cb; }
        .unknown { background-color: #fff3cd; color: #856404; border: 1px solid #ffeeba; }
        .note { font-size: 0.9em; color: #666; margin-top: 5px; }
    </style>
</head>
<body>
    <h1>🔍 Проверка ссылки на фишинг</h1>
    <p>Введите домен (например, <strong>yandex.ru</strong>) и нажмите Enter или кнопку "Проверить".</p>
    <p class="note">Внимание: проверяется только домен, вводите его без протокола (http://) и пути.</p>
    <form method="POST">
        <input type="text" name="url" placeholder="example.ru" autofocus>
        <button type="submit">Проверить</button>
    </form>

    {% if result %}
        <div class="result {{ 'phishing' if result.status == 'phishing' else 'safe' if result.status == 'trusted' else 'unknown' }}">
            <strong>Результат:</strong>
            {% if result.status == 'phishing' %}
                ⚠️ Фишинг! Подделка под {{ result.trusted }}
            {% elif result.status == 'trusted' %}
                ✅ Безопасно (доверенный домен {{ result.trusted }})
            {% else %}
                ❓ Не распознано (нет в списке доверенных)
            {% endif %}
        </div>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        url = request.form.get("url", "").strip()
        if url:
            status, trusted = check_url(url, TRUSTED)
            result = {"status": status, "trusted": trusted}
    return render_template_string(HTML, result=result)

# Обязательно для Timeweb Cloud App Platform
application = app