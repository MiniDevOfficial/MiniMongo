# MiniMongo

Anime styled MongoDB wrapper.

Example:

from minimongo import MiniMongo

mongo = MiniMongo.CreateClient(
    URI,
    "TestDB"
)

users = mongo.users

await users.create(
    {
        "_id": 1,
        "coins": 0
    }
)