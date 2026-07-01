from app.models.division import Division


class DivisionRepository:

    @staticmethod
    def create(db, division_data):
        division = Division(**division_data.dict())

        db.add(division)
        db.commit()
        db.refresh(division)

        return division

    @staticmethod
    def get_all(db):
        return db.query(Division).all()

    @staticmethod
    def get_by_id(db, division_id):
        return (
            db.query(Division)
            .filter(Division.id == division_id)
            .first()
        )

    @staticmethod
    def update(db, division_id, division_data):
        division = (
            db.query(Division)
            .filter(Division.id == division_id)
            .first()
        )

        if division:
            for key, value in division_data.dict().items():
                setattr(division, key, value)

            db.commit()
            db.refresh(division)

        return division

    @staticmethod
    def delete(db, division_id):
        division = (
            db.query(Division)
            .filter(Division.id == division_id)
            .first()
        )

        if division:
            db.delete(division)
            db.commit()

        return division