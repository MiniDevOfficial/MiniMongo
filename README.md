# 🚀 MiniMongo

`«Anime-styled asynchronous MongoDB wrapper built on top of Motor.»

MiniMongo provides a clean, beginner-friendly API with unique method names inspired by RPG and anime systems.`

**---

✨ Features

- ⚡ Async & Fast
- 🍃 MongoDB + Motor Powered
- 🎮 Anime-Inspired API
- 🔥 Simple Syntax
- 📦 Lightweight
- 🧩 Easy Integration

---**

Installation

pip install minimongo

---

Quick Start

from minimongo import MiniMongo

mongo = MiniMongo.CreateClient(
    MONGO_URI,
    "MyDatabase"
)

users = mongo.domain("Users")

---

Create Document

await users.create({
    "_id": 123,
    "name": "Sufyan",
    "coins": 500
})

---

Find Document

user = await users.locate({
    "_id": 123
})

---

Update Document

await users.evolve(
    {"_id": 123},
    {"coins": 1000}
)

---

Delete Document

await users.erase({
    "_id": 123
})

---

Check Existence

exists = await users.exists({
    "_id": 123
})

---

Increase Value

await users.increase(
    {"_id": 123},
    "coins",
    100
)

---

Decrease Value

await users.decrease(
    {"_id": 123},
    "coins",
    50
)

---

Add Item

await users.add(
    {"_id": 123},
    "inventory",
    "Pikachu"
)

---

Remove Item

await users.take(
    {"_id": 123},
    "inventory",
    "Pikachu"
)

---

Create If Missing

user = await users.set_default(
    {"_id": 123},
    {
        "coins": 0,
        "level": 1
    }
)

---

Count Documents

total = await users.all_docs()

---

Example

from minimongo import MiniMongo

mongo = MiniMongo.CreateClient(
    MONGO_URI,
    "GameDB"
)

players = mongo.domain("Players")

await players.create({
    "_id": 1,
    "coins": 500,
    "level": 1
})

await players.increase(
    {"_id": 1},
    "coins",
    250
)

player = await players.locate({
    "_id": 1
})

print(player)

---

License

MIT License

---

Made with ❤️ by MiniDevOfficial
