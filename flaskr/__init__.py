import os
from flask import Flask
from zoneinfo import ZoneInfo

def create_app(test_config=None):
    # membuat dan mengkonfigurasi aplikasi
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY='dev',
        DATABASE=os.path.join(app.instance_path, 'flaskr.sqlite')
    )

    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent=True)
    else:
        # load test config kalau ada
        app.config.from_mapping(test_config)

    #memastikan instance folder ada
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # halaman sederhana
    @app.route('/hello')
    def hello():
        return 'Hello, Flask!'
    
    from . import db
    db.init_app(app)

    from . import auth
    app.register_blueprint(auth.bp)

    from . import blog
    app.register_blueprint(blog.bp)
    app.add_url_rule('/', endpoint='index')

    @app.template_filter("wibtime")
    def wibtime(value, fmt="%d %B %Y %H:%M WIB"):
        """Ubah waktu UTC ke WIB dan formatkan jadi string."""
        if not value:
            return ""
        try:
            value = value.astimezone(ZoneInfo("Asia/Jakarta"))
        except Exception:
            pass
        return value.strftime(fmt)
    
    return app