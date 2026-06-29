from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import Config
from models import db
import routes
from authlib.integrations.flask_client import OAuth
import os

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)
    db.init_app(app)
    JWTManager(app)
    # OAuth setup
    oauth = OAuth(app)
    # Register providers if env provided
    google_id = os.environ.get('GOOGLE_CLIENT_ID')
    google_secret = os.environ.get('GOOGLE_CLIENT_SECRET')
    if google_id and google_secret:
        oauth.register(
            name='google',
            client_id=google_id,
            client_secret=google_secret,
            access_token_url='https://oauth2.googleapis.com/token',
            access_token_params=None,
            authorize_url='https://accounts.google.com/o/oauth2/v2/auth',
            authorize_params=None,
            api_base_url='https://www.googleapis.com/oauth2/v1/',
            client_kwargs={'scope': 'openid email profile'},
        )
    fb_id = os.environ.get('FACEBOOK_CLIENT_ID')
    fb_secret = os.environ.get('FACEBOOK_CLIENT_SECRET')
    if fb_id and fb_secret:
        oauth.register(
            name='facebook',
            client_id=fb_id,
            client_secret=fb_secret,
            access_token_url='https://graph.facebook.com/v10.0/oauth/access_token',
            authorize_url='https://www.facebook.com/v10.0/dialog/oauth',
            api_base_url='https://graph.facebook.com/',
            client_kwargs={'scope': 'email'},
        )
    app.oauth = oauth
    app.register_blueprint(routes.bp, url_prefix='/api')
    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
