from app.models.user import User
from app.auth.password import hash_password


class UserRepository:

    @staticmethod
    def create(db, user_data):

        user_dict = user_data.dict()

        user_dict["password"] = hash_password(
            user_dict["password"]
        )

        user = User(**user_dict)

        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    @staticmethod
    def get_all(db):
        return db.query(User).all()

    @staticmethod
    def get_by_id(db, user_id):
        return (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    @staticmethod
    def update(db, user_id, user_data):
        user = (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

        if user:
            for key, value in user_data.dict().items():
                setattr(user, key, value)

            db.commit()
            db.refresh(user)

        return user

    @staticmethod
    def delete(db, user_id):
        user = (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

        if user:
            db.delete(user)
            db.commit()

        return user