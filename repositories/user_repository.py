from core.database import get_connection
from models.user import User

class UserRepository:
    def find_user_by_email(self, email: str):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT id, password
            FROM users
            WHERE email = ?
            """,
            (email,)
        )

        result = cursor.fetchone()
        conn.close()

        return result
    
    def create_user(self, user: User) -> None:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO users (first_name, last_name, email, password)
            VALUES (?, ?, ?, ?)
            """,
            (
                user.first_name, 
                user.last_name, 
                user.email, 
                user.password
            )
        )

        conn.commit()
        conn.close()