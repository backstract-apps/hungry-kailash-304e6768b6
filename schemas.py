from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    pan_number: Optional[str]=None
    account_status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    pan_number: Optional[str]=None
    account_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Instruments(BaseModel):
    ticker_symbol: Optional[str]=None
    exchange: Optional[str]=None
    instrument_type: Optional[str]=None
    last_traded_price: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadInstruments(BaseModel):
    ticker_symbol: Optional[str]=None
    exchange: Optional[str]=None
    instrument_type: Optional[str]=None
    last_traded_price: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Trades(BaseModel):
    user_id: Optional[int]=None
    instrument_id: Optional[int]=None
    transaction_type: Optional[str]=None
    executed_price: Optional[float]=None
    executed_quantity: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadTrades(BaseModel):
    user_id: Optional[int]=None
    instrument_id: Optional[int]=None
    transaction_type: Optional[str]=None
    executed_price: Optional[float]=None
    executed_quantity: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Holdings(BaseModel):
    user_id: Optional[int]=None
    instrument_id: Optional[int]=None
    quantity: Optional[int]=None
    average_buy_price: Optional[float]=None
    is_delivery: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadHoldings(BaseModel):
    user_id: Optional[int]=None
    instrument_id: Optional[int]=None
    quantity: Optional[int]=None
    average_buy_price: Optional[float]=None
    is_delivery: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FundsLedgers(BaseModel):
    user_id: Optional[int]=None
    transaction_type: Optional[str]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadFundsLedgers(BaseModel):
    user_id: Optional[int]=None
    transaction_type: Optional[str]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTrades(BaseModel):
    user_id: Optional[int]=None
    instrument_id: Optional[int]=None
    transaction_type: Optional[str]=None
    executed_price: Optional[Any]=None
    executed_quantity: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    pan_number: Optional[str]=None
    account_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFundsLedgers(BaseModel):
    user_id: Optional[int]=None
    transaction_type: Optional[str]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    pan_number: Optional[str]=None
    account_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostHoldings(BaseModel):
    user_id: Optional[int]=None
    instrument_id: Optional[int]=None
    quantity: Optional[int]=None
    average_buy_price: Optional[Any]=None
    is_delivery: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInstruments(BaseModel):
    ticker_symbol: Optional[str]=None
    exchange: Optional[str]=None
    instrument_type: Optional[str]=None
    last_traded_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFundsLedgersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    transaction_type: Optional[str]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutHoldingsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    instrument_id: Optional[int]=None
    quantity: Optional[int]=None
    average_buy_price: Optional[Any]=None
    is_delivery: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTradesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    instrument_id: Optional[int]=None
    transaction_type: Optional[str]=None
    executed_price: Optional[Any]=None
    executed_quantity: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutInstrumentsId(BaseModel):
    id: int = Field(...)
    ticker_symbol: Optional[str]=None
    exchange: Optional[str]=None
    instrument_type: Optional[str]=None
    last_traded_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTradesIdQueryParams(BaseModel):
    """Query parameter validation for get_trades_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInstrumentsIdQueryParams(BaseModel):
    """Query parameter validation for get_instruments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFundsLedgersIdQueryParams(BaseModel):
    """Query parameter validation for get_funds_ledgers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetHoldingsIdQueryParams(BaseModel):
    """Query parameter validation for get_holdings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteHoldingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_holdings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTradesIdQueryParams(BaseModel):
    """Query parameter validation for delete_trades_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInstrumentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_instruments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFundsLedgersIdQueryParams(BaseModel):
    """Query parameter validation for delete_funds_ledgers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
