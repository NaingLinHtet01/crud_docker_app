import os
from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Item

def create_app():
    app = Flask(__name__, template_folder="templates")
    # secret key for flash messages — in production store securely
    app.config['SECRET_KEY'] = os.environ.get("FLASK_SECRET", "dev-secret-key")

    # Build DB URL from environment variables (set in docker-compose)
    user = os.environ.get("POSTGRES_USER", "postgres")
    pw = os.environ.get("POSTGRES_PASSWORD", "postgres")
    host = os.environ.get("POSTGRES_HOST", "db")
    port = os.environ.get("POSTGRES_PORT", "5432")
    name = os.environ.get("POSTGRES_DB", "appdb")
    app.config['SQLALCHEMY_DATABASE_URI'] = f"postgresql+psycopg2://{user}:{pw}@{host}:{port}/{name}"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    @app.before_first_request
    def create_tables():
        # create tables automatically if they don't exist
        db.create_all()

    @app.route("/", methods=["GET"])
    def index():
        # list items
        items = Item.query.order_by(Item.id).all()
        return render_template("list.html", items=items)

    @app.route("/create", methods=["GET", "POST"])
    def create_item():
        if request.method == "POST":
            name = request.form.get("name", "").strip()
            description = request.form.get("description", "").strip()
            quantity = request.form.get("quantity", "1").strip()
            try:
                quantity = int(quantity)
                if not name:
                    flash("Name is required.", "danger")
                else:
                    it = Item(name=name, description=description, quantity=quantity)
                    db.session.add(it)
                    db.session.commit()
                    flash("Item created.", "success")
                    return redirect(url_for("index"))
            except ValueError:
                flash("Quantity must be an integer.", "danger")
        return render_template("create.html")

    @app.route("/checkout/<int:item_id>", methods=["POST"])
    def checkout(item_id):
        # simple checkout reduces quantity by 1 if available
        item = Item.query.get_or_404(item_id)
        if item.quantity > 0:
            item.quantity -= 1
            db.session.commit()
            flash(f"Checked out 1 x {item.name}.", "success")
        else:
            flash("Item out of stock.", "warning")
        return redirect(url_for("index"))

    return app

if __name__ == "__main__":
    app = create_app()
    # for local dev inside container; we use gunicorn in production mode (docker)
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
