from flask import Flask, render_template_string

app = Flask(__name__)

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
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>gantver1.com | Блог одного игрока в покер</title>
    <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap" rel="stylesheet">
    <style>
        /* --- СВЕТЛАЯ ТЕМА (по умолчанию) --- */
        :root {
            --bg-color: #ffffff;
            --text-color: #333333;
            --header-border: #eaeaea;
            --logo-text: #111;
            --logo-subtext: #666;
            --nav-text: #111;
            --post-border: #eaeaea;
            --post-title: #111;
            --date-color: #888;
        }

        /* --- ТЕМНАЯ ТЕМА --- */
        [data-theme="dark"] {
            --bg-color: #121212;
            --text-color: #e0e0e0;
            --header-border: #333333;
            --logo-text: #ffffff;
            --logo-subtext: #aaaaaa;
            --nav-text: #e0e0e0;
            --post-border: #333333;
            --post-title: #ffffff;
            --date-color: #888888;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            transition: background-color 0.3s, color 0.3s; /* Плавный переход при смене темы */
        }
        body {
            font-family: 'Roboto', sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            line-height: 1.6;
            font-size: 15px;
        }
        /* Шапка сайта (Header) */
        .header-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 15px 40px;
            border-bottom: 1px solid var(--header-border);
            max-width: 1400px;
            margin: 0 auto;
            width: 100%;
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
            border: 2px solid var(--header-border);
        }
        .logo-text {
            font-size: 24px;
            font-weight: 800;
            letter-spacing: -1px;
            color: var(--logo-text);
        }
        .logo-subtext {
            font-size: 13px;
            color: var(--logo-subtext);
            margin-left: 5px;
            font-weight: 400;
            border-left: 1px solid var(--header-border);
            padding-left: 15px;
        }
        
        /* Блок социальных сетей и переключателя */
        .header-social {
            display: flex;
            align-items: center;
            gap: 20px;
        }
        .social-link {
            display: flex;
            align-items: center;
            gap: 8px;
            text-decoration: none;
            color: var(--nav-text);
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
        .tg-icon { fill: #0088cc; }
        .kick-icon { fill: #53fc18; }

        /* Кнопка переключения темы */
        .theme-toggle {
            background: none;
            border: none;
            cursor: pointer;
            color: var(--nav-text);
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 5px;
        }
        .theme-toggle svg {
            width: 22px;
            height: 22px;
            fill: currentColor;
        }

        /* Навигация */
        .nav-bar {
             display: flex;
            justify-content: flex-start;
            align-items: center;
            padding: 15px 40px;
            border-bottom: 1px solid var(--header-border);
            font-size: 14px;
            font-weight: 500;
            text-transform: uppercase;
            max-width: 1400px;
            margin: 0 auto;
            width: 100%;
        }
        .nav-links {
            display: flex;
            gap: 25px;
        }
        .nav-links a {
            text-decoration: none;
            color: var(--nav-text);
            transition: color 0.2s;
        }
        .nav-links a:hover {
            color: #e62222;
        }
        /* Контентная часть */
        .container {
            max-width: 1400px;
            margin: 40px auto;
            padding: 0 40px;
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
            border: 1px solid var(--post-border);
            padding: 25px;
            margin-bottom: 25px;
            border-radius: 4px;
            transition: box-shadow 0.2s;
        }
        .post:hover {
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }
        .post h2 {
            margin-bottom: 10px;
            font-size: 20px;
            color: var(--post-title);
        }
        .date {
            font-size: 13px;
            color: var(--date-color);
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
        /* --- АДАПТИВНОСТЬ ДЛЯ ТЕЛЕФОНОВ --- */
        @media (max-width: 768px) {
            .header-top {
                flex-direction: column;
                padding: 15px 20px;
                gap: 15px;
            }
            .logo-area {
                flex-direction: column;
                text-align: center;
                gap: 10px;
            }
            .logo-subtext {
                border-left: none;
                padding-left: 0;
                margin-left: 0;
                text-align: center;
            }
            .header-social {
                width: 100%;
                justify-content: center;
                gap: 15px;
            }
            .nav-bar {
                padding: 15px 20px;
                overflow-x: auto; /* Позволяет меню скроллиться вбок, если не влезает */
                white-space: nowrap;
            }
            .nav-links {
                gap: 15px;
            }
            .container {
                padding: 0 20px;
                margin: 20px auto;
            }
            .section-title {
                font-size: 20px;
            }
            .post {
                padding: 15px;
            }
        }    </style>
</head>
<body>

    <!-- Верхняя часть шапки -->
    <div class="header-top">
        <div class="logo-area">
            <img src="{{ url_for('static', filename='avatar.jpg') }}" alt="Аватар" class="avatar">
            <div class="logo-text">GANTVER1.COM</div>
            <div class="logo-subtext">Блог одного игрока в покер</div>
        </div>
        
        <!-- Блок с соцсетями и темной темой -->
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

            <!-- Кнопка смены темы -->
            <button class="theme-toggle" id="theme-toggle" title="Сменить тему">
                <svg id="theme-icon" viewBox="0 0 24 24">
                    <!-- Иконка луны (для светлой темы) -->
                    <path id="moon-icon" d="M12 3a9 9 0 1 0 9 9c0-.46-.04-.92-.1-1.36a5.389 5.389 0 0 1-4.4 2.26 5.403 5.403 0 0 1-3.14-9.8c-.44-.06-.9-.1-1.36-.1z"/>
                </svg>
            </button>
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

    <!-- Скрипт переключения темы -->
    <script>
        const toggleBtn = document.getElementById('theme-toggle');
        const moonIcon = document.getElementById('moon-icon');
        const root = document.documentElement;

        // Проверяем, сохранена ли тема в браузере
        const currentTheme = localStorage.getItem('theme');
        if (currentTheme === 'dark') {
            root.setAttribute('data-theme', 'dark');
            // Меняем иконку на солнце (просто меняем d атрибут пути для примера)
            moonIcon.setAttribute('d', 'M12 2.25a.75.75 0 01.75.75v2.25a.75.75 0 01-1.5 0V3a.75.75 0 01.75-.75zM7.5 12a4.5 4.5 0 119 0 4.5 4.5 0 01-9 0zM18.894 6.166a.75.75 0 00-1.06-1.06l-1.591 1.59a.75.75 0 101.06 1.061l1.591-1.59zM21.75 12a.75.75 0 01-.75.75h-2.25a.75.75 0 010-1.5H21a.75.75 0 01.75.75zM17.834 18.894a.75.75 0 001.06-1.06l-1.59-1.591a.75.75 0 10-1.061 1.06l1.59 1.591zM12 18a.75.75 0 01.75.75V21a.75.75 0 01-1.5 0v-2.25A.75.75 0 0112 18zM7.758 17.303a.75.75 0 00-1.061-1.06l-1.591 1.59a.75.75 0 001.06 1.061l1.591-1.59zM6 12a.75.75 0 01-.75.75H3a.75.75 0 010-1.5h2.25A.75.75 0 016 12zM6.697 7.757a.75.75 0 001.06-1.06l-1.59-1.591a.75.75 0 00-1.061 1.06l1.59 1.591z');
        }

        // Обработчик клика
        toggleBtn.addEventListener('click', () => {
            if (root.getAttribute('data-theme') === 'dark') {
                root.removeAttribute('data-theme');
                localStorage.setItem('theme', 'light');
                moonIcon.setAttribute('d', 'M12 3a9 9 0 1 0 9 9c0-.46-.04-.92-.1-1.36a5.389 5.389 0 0 1-4.4 2.26 5.403 5.403 0 0 1-3.14-9.8c-.44-.06-.9-.1-1.36-.1z');
            } else {
                root.setAttribute('data-theme', 'dark');
                localStorage.setItem('theme', 'dark');
                moonIcon.setAttribute('d', 'M12 2.25a.75.75 0 01.75.75v2.25a.75.75 0 01-1.5 0V3a.75.75 0 01.75-.75zM7.5 12a4.5 4.5 0 119 0 4.5 4.5 0 01-9 0zM18.894 6.166a.75.75 0 00-1.06-1.06l-1.591 1.59a.75.75 0 101.06 1.061l1.591-1.59zM21.75 12a.75.75 0 01-.75.75h-2.25a.75.75 0 010-1.5H21a.75.75 0 01.75.75zM17.834 18.894a.75.75 0 001.06-1.06l-1.59-1.591a.75.75 0 10-1.061 1.06l1.59 1.591zM12 18a.75.75 0 01.75.75V21a.75.75 0 01-1.5 0v-2.25A.75.75 0 0112 18zM7.758 17.303a.75.75 0 00-1.061-1.06l-1.591 1.59a.75.75 0 001.06 1.061l1.591-1.59zM6 12a.75.75 0 01-.75.75H3a.75.75 0 010-1.5h2.25A.75.75 0 016 12zM6.697 7.757a.75.75 0 001.06-1.06l-1.59-1.591a.75.75 0 00-1.061 1.06l1.59 1.591z');
            }
        });
    </script>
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
