from raiz_proyecto import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from slugify import slugify
from sqlalchemy.exc import IntegrityError

# ========================
# 🧍 MODELO USER
# ========================
class User(db.Model, UserMixin):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False, unique=True)
    email = db.Column(db.String(120), nullable=False, unique=True)
    password_hash = db.Column(db.String(128), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)

    def set_password(self, password):
        """Hashea y guarda la contraseña"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verifica la contraseña"""
        return check_password_hash(self.password_hash, password)

    def save(self):
        """Guarda el usuario en la base de datos"""
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_by_id(user_id):
        return User.query.get(user_id)

    @staticmethod
    def get_by_email(email):
        return User.query.filter_by(email=email).first()

@login_manager.user_loader
def load_user(user_id):
    return User.get_by_id(int(user_id))


# ========================
# 🧾 MODELO PRODUCTO
# ========================
class Producto(db.Model):
    __tablename__ = 'productos'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    nombre = db.Column(db.String(150), nullable=False)
    descripcion = db.Column(db.Text, nullable=True)
    precio = db.Column(db.Numeric(10, 2), nullable=False)
    stock = db.Column(db.Integer, default=0)
    slug = db.Column(db.String(160), nullable=False, unique=True)

    # Relación opcional para acceso rápido al usuario
    usuario = db.relationship('User', backref=db.backref('productos', lazy=True))

    def save(self):
        """Guarda el producto generando slug único automáticamente"""
        if not self.slug:
            self.slug = self._generate_unique_slug(self.nombre)
        db.session.add(self)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            # Si hay duplicado de slug, generar uno alternativo
            base_slug = slugify(self.nombre)
            i = 1
            new_slug = f"{base_slug}-{i}"
            while Producto.query.filter_by(slug=new_slug).first():
                i += 1
                new_slug = f"{base_slug}-{i}"
            self.slug = new_slug
            db.session.add(self)
            db.session.commit()

    def _generate_unique_slug(self, text):
        """Genera slug único a partir del nombre"""
        base_slug = slugify(text)
        slug_final = base_slug
        i = 1
        while Producto.query.filter_by(slug=slug_final).first():
            slug_final = f"{base_slug}-{i}"
            i += 1
        return slug_final

    def public_url(self):
        """URL pública del producto"""
        return f"/producto/{self.slug}/"

    @staticmethod
    def get_by_slug(slug):
        return Producto.query.filter_by(slug=slug).first()

    @staticmethod
    def get_all():
        return Producto.query.order_by(Producto.id.desc()).all()
