from sqlalchemy import String, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column
from database import base

class leccion(base):
    __tablename__ = "lecciones"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    tema: Mapped[str] = mapped_column(String(100))
    contenido: Mapped[str] = mapped_column(Text)

    

