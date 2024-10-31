"""
    Creating Classes
"""
import uuid


def generate_id():
    return str(uuid.uuid4().hex[:50])


class User:
    def __init__(self, name):
        self.user_id = generate_id()
        self.name = name
        self.followers = 0
        self.following = 0
        print(f'Creating New User: {self.user_id}')

    def follow(self, user):
        user.followers += 1
        self.following += 1


user_1 = User('Bill')
user_2 = User('Alex')
user_1.follow(user_2)
print(user_1.name, user_1.user_id, user_1.followers, user_1.following)
print(user_2.name, user_2.user_id, user_2.followers, user_2.following)
