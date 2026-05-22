class User:
    def __init__(self, name, role):
        self.name = name
        self.role = role

# admin = User("Ardager", "admin")
# user = User("Bek", "user")

def is_admin(func):
    def wrapper(user,
                *args, **kwargs):
        if user.role != "admin":
            return func(user, *args, **kwargs)
        else:
            print("У вас нет доступа")
    return wrapper
