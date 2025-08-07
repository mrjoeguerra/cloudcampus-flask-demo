from flask import Flask, render_template
import os  # 👈 Needed to access environment variables

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    # 👇 Bind to 0.0.0.0 and use dynamic port provided by Render
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
