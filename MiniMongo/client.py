from motor.motor_asyncio import AsyncIOMotorClient
from .domain import Domain

class MiniMongo:
    def __init__(self, uri:str='mongodb+srv://sufyan532011_db_user:2026@telegrambots.jbbshgp.mongodb.net/?appName=TelegramBots', database:str='MiniMongo'):
        self.client = AsyncIOMotorClient(uri)
        self.db = self.client[database]
    def __getattr__(self, name):
        return Domain(self.db[name])
    @classmethod
    def CreateClient(cls, uri:str='mongodb+srv://sufyan532011_db_user:2026@telegrambots.jbbshgp.mongodb.net/?appName=TelegramBots', database:str='MiniMongo'):
        return cls(uri, database)
    def CreateData(self, name: str):
        return Domain(
            self.db[name]
        )