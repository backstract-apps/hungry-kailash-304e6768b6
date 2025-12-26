from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    hashed_password = Column(String, primary_key=False )
    pan_number = Column(String, primary_key=False )
    account_status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Instruments(Base):
    __tablename__ = 'instruments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    ticker_symbol = Column(String, primary_key=False )
    exchange = Column(String, primary_key=False )
    instrument_type = Column(String, primary_key=False )
    last_traded_price = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Trades(Base):
    __tablename__ = 'trades'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    instrument_id = Column(Integer, primary_key=False )
    transaction_type = Column(String, primary_key=False )
    executed_price = Column(Float, primary_key=False )
    executed_quantity = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Holdings(Base):
    __tablename__ = 'holdings'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    instrument_id = Column(Integer, primary_key=False )
    quantity = Column(Integer, primary_key=False )
    average_buy_price = Column(Float, primary_key=False )
    is_delivery = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class FundsLedgers(Base):
    __tablename__ = 'funds_ledgers'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    transaction_type = Column(String, primary_key=False )
    amount = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


