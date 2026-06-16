from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

# ==================================
# MODELO ESTUDIANTE
# ==================================

class Estudiante(Base):
    __tablename__ = "estudiantes"

    id_estudiante = Column(Integer, primary_key=True)
    ci = Column(String(20), nullable=False, unique=True)
    nombres = Column(String(100), nullable=False)
    correo = Column(String(100), nullable=False, unique=True)
    fecha_registro = Column(Date)
    estado = Column(String(20))

    inscripciones = relationship(
        "Inscripcion",
        back_populates="estudiante"
    )


# ==================================
# MODELO CURSO
# ==================================

class Curso(Base):
    __tablename__ = "cursos"

    id_curso = Column(Integer, primary_key=True)
    nombre_curso = Column(String(100), nullable=False)

    inscripciones = relationship(
        "Inscripcion",
        back_populates="curso"
    )


# ==================================
# MODELO INSCRIPCION
# ==================================

class Inscripcion(Base):
    __tablename__ = "inscripciones"

    id_inscripcion = Column(Integer, primary_key=True)

    id_estudiante = Column(
        Integer,
        ForeignKey("estudiantes.id_estudiante"),
        nullable=False
    )

    id_curso = Column(
        Integer,
        ForeignKey("cursos.id_curso"),
        nullable=False
    )

    fecha_inscripcion = Column(Date)
    estado = Column(String(20))

    estudiante = relationship(
        "Estudiante",
        back_populates="inscripciones"
    )

    curso = relationship(
        "Curso",
        back_populates="inscripciones"
    )


print("Modelos ORM creados correctamente")