class User:
    def __init__(
        self,
        email: str,
        password: str,
        first_name: str = None,
        last_name: str = None
    ) -> None:

        self.email = email
        self.password = password
        self.first_name = first_name
        self.last_name = last_name