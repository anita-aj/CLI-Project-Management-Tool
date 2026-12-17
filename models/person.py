class Person:
    """A person with a name and an email address"""

    def __init__(self, name, email=""):
        self.name = name
        self.email = email

    @property
    def name(self):
        """The person's name (never empty)"""
        return self._name

    @name.setter
    def name(self, value):
        value = value.strip()
        if not value:
            raise ValueError("Name cannot be empty.")
        self._name = value

    @property
    def email(self):
        """The person's email (blank, or containing '@')."""
        return self._email

    @email.setter
    def email(self, value):
        value = value.strip()
        if value and "@" not in value:
            raise ValueError("Email must contain '@'.")
        self._email = value