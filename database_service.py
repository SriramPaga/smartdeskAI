import pymongo
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from datetime import datetime
import logging
import os
from bson.objectid import ObjectId  
from dotenv import load_dotenv

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
load_dotenv() 
MONGO_URI = os.getenv("MONGO_URI")
class DatabaseService:
    def __init__(self):
        self.client = None
        self.db = None
        self.tickets_collection = None
        self._connect()
   
    def _connect(self):
        """Initialize MongoDB connection with error handling."""
        try:
            self.client = pymongo.MongoClient(MONGO_URI, 
                                            serverSelectionTimeoutMS=5000)
            self.client.admin.command('ping')
            self.db = self.client["it_support_db"]
            self.tickets_collection = self.db["tickets"]
            logger.info("MongoDB connection established successfully")
        except (ConnectionFailure, ServerSelectionTimeoutError) as e:
            logger.error(f"MongoDB connection failed: {e}")
            raise Exception(f"Database connection error: {e}")
    
    def create_ticket(self, user, issue, priority, category, sentiment, effort, engineer):
        """Create new support ticket."""
        ticket_data = {
            "user": user,
            "issue": issue,
            "priority": priority,
            "category": category,
            "sentiment": sentiment,
            "status": "Open",
            "assigned_to": engineer,
            "effort_estimate": effort,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        result = self.tickets_collection.insert_one(ticket_data)
        return str(result.inserted_id)
    
    def fetch_tickets_by_engineer(self, engineer_name):
        """Fetch tickets assigned to specific engineer."""
        return list(self.tickets_collection.find({"assigned_to": engineer_name}))
    
    def fetch_all_tickets(self):
        """Fetch all tickets for admin dashboard."""
        return list(self.tickets_collection.find())
    
    def update_ticket_status(self, ticket_id, new_status, engineer_name=None):
        """Update ticket status and assignment."""
        update_data = {
            "status": new_status,
            "updated_at": datetime.utcnow()
        }
        if engineer_name:
            update_data["assigned_to"] = engineer_name
        
        result = self.tickets_collection.update_one(
            {"_id": ObjectId(ticket_id)}, 
            {"$set": update_data}
        )
        return result.modified_count > 0
