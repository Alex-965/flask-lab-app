import os
from app import create_app, db
from dotenv import load_dotenv

load_dotenv()

config_name = os.environ.get('FLASK_ENV') or 'default'

app = create_app(config_name)

@app.shell_context_processor
def make_shell_context():
    from app.posts.models import Post
    return dict(db=db, Post=Post)

if __name__ == "__main__":
    app.run(port=5050, debug=True)