
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def hello():
    return render_template_string("""
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Noussaiba El Jazzar - Docker TP</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #080f1f, #132d46);
            color: white;
            text-align: center;
            min-height: 100vh;
        }

        header {
            padding: 25px;
            background: #080f1f;
            border-bottom: 1px solid #38bdf8;
            color: #38bdf8;
            font-size: 24px;
            font-weight: bold;
        }

        .container {
            max-width: 1000px;
            margin: 50px auto;
            padding: 30px;
        }

        .logo {
            font-size: 90px;
        }

        h1 {
            font-size: 38px;
            margin-bottom: 15px;
        }

        h2 {
            color: #38bdf8;
            font-size: 32px;
        }

        p {
            color: #b8c7dc;
            line-height: 1.6;
        }

        .subtitle {
            color: #38bdf8;
            letter-spacing: 3px;
        }

        .cards {
            display: flex;
            justify-content: center;
            flex-wrap: wrap;
            gap: 20px;
            margin: 40px 0;
        }

        .card {
            background: #111d30;
            border: 1px solid #284761;
            border-radius: 15px;
            padding: 25px;
            width: 230px;
            transition: 0.3s;
        }

        .card:hover {
            transform: translateY(-8px);
            border-color: #38bdf8;
            box-shadow: 0 0 20px #38bdf844;
        }

        .icon {
            font-size: 45px;
        }

        .card h3 {
            color: #38bdf8;
        }

        .status {
            background: #103528;
            color: #4ade80;
            padding: 18px;
            border-radius: 10px;
            border: 1px solid #4ade80;
            font-weight: bold;
        }

        footer {
            padding: 25px;
            color: #94a3b8;
        }
    </style>
</head>

<body>

    <header>
        DevOps & MLOps
    </header>

    <div class="container">

        <div class="logo">🐳</div>

        <p class="subtitle">TP4 - DOCKER</p>

        <h1>Bienvenue dans mon application</h1>

        <h2>Noussaiba El Jazzar</h2>

        <p>
            Étudiante en ingénierie de
            l'intelligence artificielle
            <br>
            ENIAD Berkane
        </p>

        <div class="cards">

            <div class="card">
                <div class="icon">🐳</div>
                <h3>Docker</h3>
                <p>Conteneurisation de l'application</p>
            </div>

            <div class="card">
                <div class="icon">🌐</div>
                <h3>Flask</h3>
                <p>Développement de l'application web</p>
            </div>

            <div class="card">
                <div class="icon">🐍</div>
                <h3>Python</h3>
                <p>Langage de programmation du backend</p>
            </div>

        </div>

        <div class="status">
            ✓ Application Docker opérationnelle
        </div>

    </div>

    <footer>
        © 2026 - Noussaiba El Jazzar | ENIAD Berkane
    </footer>

</body>
</html>
    """)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
