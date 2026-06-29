from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Professional Flask App</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            }

            body {
                height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                background: linear-gradient(135deg, #0f172a, #1e293b, #334155);
                color: white;
            }

            .container {
                text-align: center;
                background: rgba(255, 255, 255, 0.08);
                backdrop-filter: blur(12px);
                padding: 50px;
                border-radius: 20px;
                box-shadow: 0 10px 40px rgba(0,0,0,0.3);
                max-width: 700px;
                width: 90%;
                animation: fadeIn 1s ease-in-out;
            }

            h1 {
                font-size: 3rem;
                margin-bottom: 15px;
                color: #38bdf8;
            }

            p {
                font-size: 1.1rem;
                line-height: 1.8;
                color: #e2e8f0;
                margin-bottom: 30px;
            }

            .btn {
                display: inline-block;
                padding: 14px 30px;
                background: #38bdf8;
                color: #0f172a;
                text-decoration: none;
                font-weight: bold;
                border-radius: 10px;
                transition: 0.3s;
            }

            .btn:hover {
                background: #0ea5e9;
                transform: translateY(-3px);
                box-shadow: 0 8px 20px rgba(56, 189, 248, 0.4);
            }

            .features {
                display: flex;
                justify-content: center;
                gap: 20px;
                margin-top: 35px;
                flex-wrap: wrap;
            }

            .feature {
                background: rgba(255,255,255,0.08);
                padding: 15px;
                border-radius: 12px;
                width: 180px;
                transition: 0.3s;
            }

            .feature:hover {
                transform: scale(1.05);
                background: rgba(255,255,255,0.15);
            }

            @keyframes fadeIn {
                from {
                    opacity: 0;
                    transform: translateY(20px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }
        </style>
    </head>
    <body>

        <div class="container">
            <h1>🚀 Welcome</h1>

            <p>
                Your Flask application is running successfully.
                This modern dashboard demonstrates a professional,
                responsive, and visually appealing UI built with
                pure HTML and CSS.
            </p>

            <a href="#" class="btn">Get Started</a>

            <div class="features">
                <div class="feature">
                    <h3>⚡ Fast</h3>
                    <p>Optimized for performance.</p>
                </div>

                <div class="feature">
                    <h3>🎨 Modern</h3>
                    <p>Clean and responsive design.</p>
                </div>

                <div class="feature">
                    <h3>🔒 Secure</h3>
                    <p>Built with Flask best practices.</p>
                </div>
            </div>
        </div>

    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)