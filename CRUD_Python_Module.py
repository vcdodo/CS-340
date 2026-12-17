# Example Python Code to Insert a Document 

from pymongo import MongoClient, ReturnDocument
from pymongo.errors import PyMongoError
from bson.objectid import ObjectId 

class AnimalShelter(): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (username, password,HOST,PORT)) 
        self.database = self.client[DB] 
        self.collection = self.database[COL]
         

    # Method to return the next available record number for use in the create method
    def get_next_record_number(self):
        """
        Returns the next sequential number. Uses a counters collection to maintain sequence values
        """
        try:
            counter = self.database.counters.find_one_and_update(
                {"_id": "animalId"}, 
                { "$inc": {"sequence_value": 1}},
                upsert=True,
                return_document=ReturnDocument.AFTER
            )
            return counter["sequence_value"]
        
        except PyMongoError:
            return None
            
    # Method to implement the C in CRUD. 
    def create(self, data: dict) -> bool:
        """ data is a document e.g. {"name: "Poppy", "animal_type": "dog" }"""
        if not isinstance(data, dict):
            return False
        
        try:
            # Generate next record number
            next_id = self.get_next_record_number()
            
            if next_id == None:
                return False
            
            # Add record number to document
            data["record_number"] = next_id
            
            # Insert the new record and return the result of the insertion
            result = self.collection.insert_one(data)
            return result.acknowledged
        
        except PyMongoError: 
            return False 

    # Method to implement the R in CRUD.
    def read(self, query: dict=None, projection: dict=None) -> list:
        """query is a key/value filter, e.g. {"animal_type": "dog"}."""
        
        # Determine if the query is of type dict; if not, return an empty list
        if not isinstance(query, dict):
            return []
        
        # Determine the content of the projection. If it is none, then strip at least t
        # the _id field from the dataframe
        if projection is None:
            projection = {"_id": 0}
        try:
            cursor = self.collection.find(query, projection)
            return list(cursor)
        except PyMongoError:
            return []
        
    # Method to retrieve all documents in the collection
    def retrieve_all(self) -> list:
        """
        Returns all documents in the collection.

        Returns:
            list: All documents in the animals collection.
        """
        try:
            return list(self.collection.find({}))
        except PyMongoError:
            return []
        
    # Method to implement the U in CRUD
    def update(self, query: dict, updateData: dict, multiple: bool = False) -> int:
        """
        Updates document(s) matching the query.

        Parameters:
            query (dict): Filter criteria used to locate document(s)
                                   Example: {"animal_type": "dog"}

            updateData (dict): Key/value pairs to update
                               Example: {"name": "Buddy"}

            multiple (bool): If True, updates all matching documents.
                             If False, updates only the first matching document.

        Returns:
            int: Number of documents modified.
        """
        # If query or updateData is not of type dict, return 0
        if not isinstance(query, dict) or not isinstance(updateData, dict):
            return 0

        try:
            if multiple: # If the data to be update pertains to multiple records, update all the affected records and return the number of updated records
                result = self.collection.update_many(
                    query,
                    {"$set": updateData}
                )
            else: # If the data to be update pertains to a single record, update only the single record and return the number of updated records
                result = self.collection.update_one(
                    query,
                    {"$set": updateData}
                )

            return result.modified_count

        except PyMongoError:
            return 0
        
    
    # Method to implement the D in CRUD
    def delete(self, query: dict, multiple: bool = False) -> int:
        """
        Deletes document(s) matching the query.

        Parameters:
            query (dict): Filter criteria used to locate document(s)
                                   Example: {"animal_type": "dog"}

            multiple (bool): If True, deletes all matching documents.
                             If False, deletes only the first matching document.

        Returns:
            int: Number of documents removed from the collection.
        """
        # If query is not of type dict, return 0
        if not isinstance(query, dict):
            return 0

        try:
            if multiple: # If multiple records matches the query, return the number of records deleted
                result = self.collection.delete_many(query)
            else: # If one record matches the query, return 1
                result = self.collection.delete_one(query)

            return result.deleted_count

        except PyMongoError:
            return 0