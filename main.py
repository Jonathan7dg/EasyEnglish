from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import session
from database import get_db
import models, ai_service

app = FastAPI()

@app.post("/generar-leccion/{nivel}/{tema}")
def crear_leccion(nivel: str, tema: str, db: session = Depends(get_db)):
    try:
        # 1. llamada a la ia
        contenido_ia = ai_service.generar_contenido_leccion(tema, nivel)
        
        # 2. creación del objeto con los campos correctos (tema y contenido)
        nueva_leccion = models.leccion(
            tema=tema,
            contenido=contenido_ia
        )
        
        db.add(nueva_leccion)
        db.commit()
        db.refresh(nueva_leccion)
        
        return {"status": "success", "data": nueva_leccion}
        
    except Exception as e:
        # hacemos rollback si falla la base de datos
        db.rollback()
        # convertimos el error a texto para que no detenga el servidor
        error_msg = str(e).lower()
        raise HTTPException(status_code=500, detail=f"error: {error_msg}")

@app.get("/lecciones/")
def obtener_lecciones(db: session = Depends(get_db)):
    return db.query(models.leccion).all()


