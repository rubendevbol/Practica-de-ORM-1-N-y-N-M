from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///libreria.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

libro_genero = db.Table(
    "libro_genero",
    db.Column("libro_id", db.Integer, db.ForeignKey("libros.id"), primary_key=True),
    db.Column("genero_id", db.Integer, db.ForeignKey("generos.id"), primary_key=True)
    
)

class Libro(db.Model):
    __tablename__ = "libros"
    id = db.Column(db.Integer, primary_key = True)
    titulo = db.Column(db.String, nullable = False)
    anio = db.Column(db.Integer, nullable = False)
    # Cada libro pertenece a un solo autor.
    autor_id = db.Column(db.Integer, db.ForeignKey("autores.id"), nullable=False)
    
    autor = db.relationship("Autor", back_populates = "libros")
    
    generos = db.relationship("Genero", secondary=libro_genero, back_populates="libros")
    
    
    def __repr__(self):
        return f"Titulo: {self.titulo} - Año: {self.anio}"



class Autor(db.Model):
    __tablename__ = "autores"
    id = db.Column(db.Integer, primary_key = True)
    nombre = db.Column(db.String, nullable = False)
    nacionalidad = db.Column(db.String, nullable = False)
    
    #realcion de 1 - N
    libros = db.relationship("Libro", back_populates="autor", cascade = "all, delete-orphan")
    
    def __repr__(self):
        return f"Nombre: {self.nombre} - Nacionalidad: {self.nacionalidad}"


class Genero(db.Model):
    __tablename__ = "generos"
    id = db.Column(db.Integer, primary_key = True)
    nombre = db.Column(db.String, nullable = False )
    
    libros = db.relationship("Libro", secondary = libro_genero, back_populates = "generos")
    
    def __repr__(self):
        return f"Genero: '{self.nombre}'"
    


def init_db():
    with app.app_context():
        db.create_all()
        print("Database Created!!")
        

def insertar_datos():
    with app.app_context():
        #AUTORES INSTACIAS DEL MODELO AUTOR
        a1 = Autor(nombre="Marcos DaPaul", nacionalidad="Brasilera")
        a2 = Autor(nombre="Gabriel Garcia Marquez", nacionalidad="Colombiano")
        a3 = Autor(nombre="George Orwell", nacionalidad="Británico")
        a4 = Autor(nombre="J.K. Rowling", nacionalidad="Británica")
        a5 = Autor(nombre="Julio Verne", nacionalidad="Francés")
        a6 = Autor(nombre="Thomas H. Cormen", nacionalidad="Estadounidense")
        a7 = Autor(nombre="Paul Deitel", nacionalidad="Estadounidense")
        a8 = Autor(nombre="Robert C. Martin", nacionalidad="Estadounidense")
        a9 = Autor(nombre="Gilbert Strang", nacionalidad="Estadounidense")
        
        g1 = Genero(nombre="Realismo Magico")
        g2 = Genero(nombre="Novela Corta")
        g3 = Genero(nombre="Drama")
        g4 = Genero(nombre="Satira politica")
        g5 = Genero(nombre="Ciencia Ficcion")
        g6 = Genero(nombre="Fantasia")
        g7 = Genero(nombre="Aventura")
        g8 = Genero(nombre="Algoritmos")
        g9 = Genero(nombre="Programacion")
        g10 = Genero(nombre="Arquitectura de Software")
        g11 = Genero(nombre="Calculo")
        g12 = Genero(nombre="Programacion en C")
        g13 = Genero(nombre="Programacion en JAVA")
        g14 = Genero(nombre="Programacion en PYTHON")
        
        l1  = Libro(titulo="Cien años de Soledad",anio=1967, autor=a2, generos=[g1])
        l2  = Libro(titulo="Cronica de una Muerte Anunciada",anio=1981, autor=a2, generos=[g2, g3])
        l3  = Libro(titulo="Rebelion en la Granja",anio=1945, autor=a3, generos=[g4])
        l4  = Libro(titulo="1984",anio=1949, autor=a3, generos=[g4, g5])
        l5  = Libro(titulo="Harry Potter y la piedra filosofal",anio=1997, autor=a4, generos=[g6])
        l6  = Libro(titulo="La vuelta al mundo en 80 dias",anio=1873, autor=a5, generos=[g7, g5])
        l7  = Libro(titulo="Algorithms Unlocked",anio=2013, autor=a6, generos=[g8])
        l8  = Libro(titulo="Clean Code",anio=2008, autor=a8, generos=[g9, g10])
        l9  = Libro(titulo="Clean Architecture",anio=2014, autor=a8, generos=[g10])
        l10 = Libro(titulo="Calculus",anio=1991, autor=a9, generos=[g11])
        l11 = Libro(titulo="C How to Program",anio=1990, autor=a7, generos=[g12])
        l12 = Libro(titulo="Java How to Program",anio=1996, autor=a7, generos=[g13])
        l13 = Libro(titulo="Python for Programmers",anio=2020, autor=a7, generos=[g9, g14])
        
        
        
        
        
        db.session.add_all([
            a1,a2,a3,a4,a5,a6,a7,a8,a9,
            g1,g2,g3,g4,g5,g6,g7,g8,g9,g10,g11,g12,g13,g14,
            l1,l2,l3,l4,l5,l6,l7,l8,l9,l10,l11,l12,l13])
        db.session.commit()
        print("Datos Insertados Correctamente")
        

def consultar_datos():
    with app.app_context():
        print("\nListado Autores por sus Libros")
        autores = Autor.query.all()
        for autor in autores:
            print(f"\nAutor: {autor.nombre} ({autor.nacionalidad})")
            if autor.libros:
                for libro in autor.libros:
                    print(f"  - {libro.titulo} ({libro.anio})")
            else: print("    sin libros registrados   ")
            
        print("\nGeneros con sus Libros ")
        generos = Genero.query.all()
        for genero in generos:
            print(f"\nGenero: {genero.nombre}")
            if genero.libros:
                for libro in genero.libros:
                    print(f"  - {libro.titulo} ({libro.anio})")
            else: print("***** sin libros registrados *****")
            

def actualizar_datos():
    with app.app_context():
        libro = Libro.query.filter_by(id=5).first()
        if libro:
            libro.titulo = "TITULO ACTUALIZADO"
            db.session.commit()
            print("----- Libro Actualizado_____")
            
        else: print("***** libro no encontrado ***** ")
        
def eliminar_datos():
    with app.app_context():
        autor = Autor.query.filter_by(id=2).first()
        if autor:
            print(f"\nEliminando autor: {autor.nombre}")
            db.session.delete(autor)
            db.session.commit()
            print("______Autor y libros eliminados------")
        else: print("**** Autor no encontrado ****")
        
if __name__ == "__main__":
    # Ejecutar en este orden para la practica:
    # init_db()
    # insertar_datos()
    # consultar_datos()
    # actualizar_datos()
    # eliminar_datos()
    pass