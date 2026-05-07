from database import sessionlocal
import models

def mostrar_lecciones():
    db = sessionlocal()
    lecciones = db.query(models.leccion).all()
    for l in lecciones:
        print(f"tema: {l.tema}\ncontenido: {l.contenido[:100]}...\n")
    db.close()

if __name__ == "__main__":
    mostrar_lecciones()

