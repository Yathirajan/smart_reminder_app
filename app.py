"from flask import Flask\napp = Flask(__name__)\n\n@app.route('/')\ndef home():\n    return 'Smart Reminder App Running!'\n\nif __name__ == '__main__':\n    app.run(debug=True)" 
