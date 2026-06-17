class Domain:
    def __init__(self, collection):
        self.collection = collection
    async def create(self, data:dict):
        result = await self.collection.insert_one(data)
        return result.inserted_id
    async def locate(self, query:dict):
        return await self.collection.find_one(query)
    async def evolve(self, query:dict, data:dict):
        return await self.collection.update_one(
            query,
            {'$set': data}
        )
    async def erase(self, query:dict):
        return await self.collection.delete_one(query)
    async def exists(self, query:dict):
        document = await self.collection.find_one(query)
        return document is not None
    async def all_docs(self, query:dict={}):
        return await self.collection.count_documents(query)
    async def increase(self, query:dict, field:str, amount:int):
        return await self.collection.update_one(
            query,
            {'$inc': {field: amount}}
        )
    async def decrease(self, query:dict, field:str, amount:int):
        return await self.collection.update_one(
            query,
            {'$inc': {field: -amount}}
        )
    async def add(self, query:dict, field:str, item):
        return await self.collection.update_one(
            query,
            {'$push': {field: item}}
        )
    async def take(self, query:dict, field:str, item):
        return await self.collection.update_one(
            query,
            {'$pull': {field: item}}
        )
    async def set_default(self, query:dict, defaults:dict):
        await self.collection.update_one(
            query,
            {
                '$setOnInsert': defaults
            },
            upsert=True
        )
        return await self.locate(query)
    async def create_many(self, documents:list):
        result = await self.collection.insert_many(documents)
        return results.inserted_ids
    async def erase_all(self, query:dict):
        return await self.collection.delete_many(query)
    async def evolve_many(self, query:dict, data:dict):
        return await self.collection.update_many(
            query,
            {'$set': data}
        )
    async def total(self):
        return await self.collection.count_documents({})
    async def highest(self, field:str):
        return await self.collection.find_one(sort=[(field, -1)])
    
    async def lowest(self, field:str):
        return await self.collection.find_one(sort=[(field, 1)])
    