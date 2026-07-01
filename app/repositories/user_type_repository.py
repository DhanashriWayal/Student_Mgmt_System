from app.models.user_type import UserType


class UserTypeRepository:

    @staticmethod
    def create(db, user_type_data):
        user_type = UserType(**user_type_data.dict())

        db.add(user_type)
        db.commit()
        db.refresh(user_type)

        return user_type

    @staticmethod
    def get_all(db):
        return db.query(UserType).all()

    @staticmethod
    def get_by_id(db, user_type_id):
        return (
            db.query(UserType)
            .filter(UserType.id == user_type_id)
            .first()
        )

    @staticmethod
    def update(db, user_type_id, user_type_data):
        user_type = (
            db.query(UserType)
            .filter(UserType.id == user_type_id)
            .first()
        )

        if user_type:
            for key, value in user_type_data.dict().items():
                setattr(user_type, key, value)

            db.commit()
            db.refresh(user_type)

        return user_type

    @staticmethod
    def delete(db, user_type_id):
        user_type = (
            db.query(UserType)
            .filter(UserType.id == user_type_id)
            .first()
        )

        if user_type:
            db.delete(user_type)
            db.commit()

        return user_type