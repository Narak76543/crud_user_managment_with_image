from sqlalchemy import Column , Integer , String
from core.db import Base

class User(Base):
    __tablename__ = "user_s"

    id           = Column ( Integer , primary_key = True , index= True)
    name         = Column ( String  , nullable = False , index= True)
    email        = Column ( String  , nullable = False , index= True)
    phone_number = Column ( String  , nullable = True  , index= True)
    job          = Column ( String  , nullable = False , index= True)
    image_url    = Column (String   , nullable=True)