from pydantic import BaseModel


class UserModel(BaseModel):
    username: str
    email: str
    password: str
    first_name: str
    last_name: str
    age: str
    twitch: str = ""
    discord: str = ""
    steam: str = ""
    coin: str = "0"
    role: str = "gamer"