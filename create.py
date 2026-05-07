from database import sessionlocal, engine, base
import models, ai_service

# crear tablas si no existen
base.metadata.create_all(bind=engine)

def crear_leccion_a1(tema_especifico):
    db = sessionlocal()
    contenido = ai_service.generar_contenido_leccion(tema_especifico, "a1")
    nueva = models.leccion(tema=tema_especifico, contenido=contenido)
    db.add(nueva)
    db.commit()
    print(f"lección de {tema_especifico} creada.")
    db.close()

if __name__ == "__main__":
    crear_leccion_a1("present simple")

