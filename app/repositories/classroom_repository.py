from app.models.classroom import Classroom


class ClassroomRepository:

    @staticmethod
    def create(db, classroom_data):
        classroom = Classroom(**classroom_data.dict())

        db.add(classroom)
        db.commit()
        db.refresh(classroom)

        return classroom

    @staticmethod
    def get_all(db):
        return db.query(Classroom).all()

    @staticmethod
    def get_by_id(db, classroom_id):
        return (
            db.query(Classroom)
            .filter(Classroom.id == classroom_id)
            .first()
        )

    @staticmethod
    def update(db, classroom_id, classroom_data):
        classroom = (
            db.query(Classroom)
            .filter(Classroom.id == classroom_id)
            .first()
        )

        if classroom:
            for key, value in classroom_data.dict().items():
                setattr(classroom, key, value)

            db.commit()
            db.refresh(classroom)

        return classroom

    @staticmethod
    def delete(db, classroom_id):
        classroom = (
            db.query(Classroom)
            .filter(Classroom.id == classroom_id)
            .first()
        )

        if classroom:
            db.delete(classroom)
            db.commit()

        return classroom