from flask import Flask, render_template, request, Response
from model_utils import generate_stream
from tinydb import TinyDB
from datetime import datetime

app = Flask(__name__)
db = TinyDB('webApp/chatHistoryDb.json')

@app.route('/', methods=['GET'])
def index():
    # Fetch last 10 chat history entries (most recent first)
    history = db.all()[-10:][::-1] if len(db) > 0 else []
    return render_template('index.html', history=history)

@app.route('/stream', methods=['GET'])
def stream():
    prompt: str = request.args.get('prompt', '')
    temp: float = float(request.args.get('temp', 0.7))
    max_tokens: int = int(request.args.get('max_tokens', 128))
    response_chunks = []
    def event_stream():
        for chunk in generate_stream(prompt, temp=temp, max_tokens=max_tokens):
            response_chunks.append(chunk)
            yield f"data: {chunk}\n\n"
    def log_request():
        db.insert({
            'prompt': prompt,
            'temp': temp,
            'max_tokens': max_tokens,
            'datetime': datetime.now().isoformat(),
            'response': ''.join(response_chunks)
        })
    def generate_response():
        for chunk in event_stream():
            yield chunk
        log_request()
    return Response(generate_response(), mimetype='text/event-stream')

if __name__ == '__main__':
    import webbrowser
    port = 5000
    webbrowser.open(f'http://127.0.0.1:{port}/')
    app.run(debug=False, port=port)
