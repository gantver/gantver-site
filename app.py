from flask import Flask, render_template_string

app = Flask(__name__)

# Твои посты
posts = [
    {
        "title": "Мой первый стрим на AKS Poker!",
        "date": "10 Декабря 2026",
        "content": "Вчера затащил турнир на билеты. Залетай на мой стрим каждую пятницу в 20:00!",
        "link": "https://landing.aks001.com/invite-bonus?referralCode=95VA4L",
        "link_text": "🎰 Зарегистрироваться в AKS Poker"
    },
    {
        "title": "Почему я выбрал AKS Poker?",
        "date": "5 Декабря 2026",
        "content": "Быстрые выводы, крипта, P2P. Мой личный опыт игры и выводов.",
        "link": "https://landing.aks001.com/invite-bonus?referralCode=95VA4L",
        "link_text": "🔗 Получить бонус"
    }
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>gantver1.com | Блог одного игрока в покер</title>
    <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap" rel="stylesheet">
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        body {
            font-family: 'Roboto', sans-serif;
            background-color: #ffffff;
            color: #333333;
            line-height: 1.6;
            font-size: 15px;
        }
        /* Шапка сайта (Header) */
        .header-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 15px 40px;
            border-bottom: 1px solid #eaeaea;
        }
        .logo-area {
            display: flex;
            align-items: center;
            gap: 15px;
        }
        .avatar {
            width: 45px;
            height: 45px;
            border-radius: 50%;
            object-fit: cover;
            border: 2px solid #eaeaea;
        }
        .logo-text {
            font-size: 24px;
            font-weight: 800;
            letter-spacing: -1px;
            color: #111;
        }
        .logo-subtext {
            font-size: 13px;
            color: #666;
            margin-left: 5px;
            font-weight: 400;
            border-left: 1px solid #ccc;
            padding-left: 15px;
        }
        
        /* Блок социальных сетей */
        .header-social {
            display: flex;
            align-items: center;
            gap: 20px; /* Расстояние между ссылками */
        }
        .social-link {
            display: flex;
            align-items: center;
            gap: 8px;
            text-decoration: none;
            color: #111;
            font-weight: 700;
            font-size: 16px;
            transition: opacity 0.2s;
        }
        .social-link:hover {
            opacity: 0.7;
        }
        .social-icon {
            width: 24px;
            height: 24px;
        }
        /* Цвета иконок */
        .tg-icon { fill: #0088cc; }
        .kick-icon { fill: #53fc18; } /* Фирменный зеленый цвет Kick */

        /* Навигация */
        .nav-bar {
            display: flex;
            justify-content: flex-start;
            align-items: center;
            padding: 15px 40px;
            border-bottom: 1px solid #eaeaea;
            font-size: 14px;
            font-weight: 500;
            text-transform: uppercase;
        }
        .nav-links {
            display: flex;
            gap: 25px;
        }
        .nav-links a {
            text-decoration: none;
            color: #111;
            transition: color 0.2s;
        }
        .nav-links a:hover {
            color: #e62222;
        }
        /* Контентная часть */
        .container {
            max-width: 1000px;
            margin: 40px auto;
            padding: 0 20px;
        }
        .section-title {
            font-size: 22px;
            font-weight: 700;
            margin-bottom: 25px;
            border-left: 4px solid #e62222;
            padding-left: 10px;
        }
        /* Карточки постов */
        .post {
            border: 1px solid #eaeaea;
            padding: 25px;
            margin-bottom: 25px;
            border-radius: 4px;
            transition: box-shadow 0.2s;
        }
        .post:hover {
            box-shadow: 0 4px 12px rgba(0,0,0,0.05);
        }
        .post h2 {
            margin-bottom: 10px;
            font-size: 20px;
            color: #111;
        }
        .date {
            font-size: 13px;
            color: #888;
            margin-bottom: 15px;
        }
        .btn {
            display: inline-block;
            background-color: #e62222;
            color: #fff;
            padding: 10px 20px;
            text-decoration: none;
            border-radius: 4px;
            font-weight: 500;
            margin-top: 15px;
            transition: background-color 0.2s;
        }
        .btn:hover {
            background-color: #b31212;
        }
    </style>
</head>
<body>

    <!-- Верхняя часть шапки -->
    <div class="header-top">
        <div class="logo-area">
            <img src="{{ url_for('static', filename='avatar.jpg') }}" alt="Аватар" class="avatar">
            <div class="logo-text">GANTVER1.COM</div>
            <div class="logo-subtext">Блог одного игрока в покер</div>
        </div>
        
        <!-- Блок с соцсетями -->
        <div class="header-social">
            <!-- Телеграм -->
            <a href="https://t.me/gantverrr" target="_blank" class="social-link">
                <svg class="social-icon tg-icon" viewBox="0 0 24 24">
                    <path d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/>
                </svg>
                gantver1
            </a>
            
            <!-- Kick -->
            <a href="https://kick.com/gantver1" target="_blank" class="social-link">
                <svg class="social-icon kick-icon" viewBox="0 0 24 24">
                    <path d="M1.333 0h8v5.333h2.667V2.667h2.667V0h8v8h-2.667v2.667h-2.666v2.666h2.666V16h2.667v8h-8v-2.667h-2.667v-2.666H9.333V24h-8V0zm10.667 10.667v2.666h2.667v-2.666H12z"/>
                </svg>
                gantver1
            </a>
        </div>
    </div>

    <!-- Навигационное меню -->
    <div class="nav-bar">
        <div class="nav-links">
            <a href="#">Новости</a>
            <a href="#">Блог</a>
            <a href="#">Покерные румы</a>
            <a href="#">Стримы</a>
        </div>
    </div>

    <!-- Основной контент -->
    <div class="container">
        <div class="section-title">Новости</div>
        
        {% for post in posts %}
        <div class="post">
            <h2>{{ post.title }}</h2>
            <div class="date">{{ post.date }}</div>
            <p>{{ post.content }}</p>
            <a href="{{ post.link }}" class="btn" target="_blank">{{ post.link_text }}</a>
        </div>
        {% endfor %}

    </div>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE, posts=posts)

if __name__ == '__main__':
    import os
port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port)
