from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_trades(db: Session, raw_data: schemas.PostTrades):
    user_id: int = raw_data.user_id
    instrument_id: int = raw_data.instrument_id
    transaction_type: str = raw_data.transaction_type
    executed_price: float = raw_data.executed_price
    executed_quantity: int = raw_data.executed_quantity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "instrument_id": instrument_id,
        "executed_price": executed_price,
        "transaction_type": transaction_type,
        "executed_quantity": executed_quantity,
    }
    new_trades = models.Trades(**record_to_be_added)
    db.add(new_trades)
    db.commit()
    # db.refresh(new_trades)
    trades_inserted_record = new_trades.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trades_inserted_record": trades_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    hashed_password: str = raw_data.hashed_password
    pan_number: str = raw_data.pan_number
    account_status: str = raw_data.account_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "pan_number": pan_number,
            "created_at_dt": created_at_dt,
            "account_status": account_status,
            "hashed_password": hashed_password,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_instruments(db: Session):

    query = db.query(models.Instruments)

    instruments_all = query.all()
    instruments_all = (
        [new_data.to_dict() for new_data in instruments_all]
        if instruments_all
        else instruments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instruments_all": instruments_all},
    }
    return res


async def get_trades(db: Session):

    query = db.query(models.Trades)

    trades_all = query.all()
    trades_all = (
        [new_data.to_dict() for new_data in trades_all] if trades_all else trades_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trades_all": trades_all},
    }
    return res


async def get_trades_id(db: Session, id: int):

    query = db.query(models.Trades)
    query = query.filter(and_(models.Trades.id == id))

    trades_one = query.first()

    trades_one = (
        (trades_one.to_dict() if hasattr(trades_one, "to_dict") else vars(trades_one))
        if trades_one
        else trades_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trades_one": trades_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_funds_ledgers(db: Session):

    query = db.query(models.FundsLedgers)

    funds_ledgers_all = query.all()
    funds_ledgers_all = (
        [new_data.to_dict() for new_data in funds_ledgers_all]
        if funds_ledgers_all
        else funds_ledgers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funds_ledgers_all": funds_ledgers_all},
    }
    return res


async def get_holdings(db: Session):

    query = db.query(models.Holdings)

    holdings_all = query.all()
    holdings_all = (
        [new_data.to_dict() for new_data in holdings_all]
        if holdings_all
        else holdings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"holdings_all": holdings_all},
    }
    return res


async def get_instruments_id(db: Session, id: int):

    query = db.query(models.Instruments)
    query = query.filter(and_(models.Instruments.id == id))

    instruments_one = query.first()

    instruments_one = (
        (
            instruments_one.to_dict()
            if hasattr(instruments_one, "to_dict")
            else vars(instruments_one)
        )
        if instruments_one
        else instruments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instruments_one": instruments_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_funds_ledgers_id(db: Session, id: int):

    query = db.query(models.FundsLedgers)
    query = query.filter(and_(models.FundsLedgers.id == id))

    funds_ledgers_one = query.first()

    funds_ledgers_one = (
        (
            funds_ledgers_one.to_dict()
            if hasattr(funds_ledgers_one, "to_dict")
            else vars(funds_ledgers_one)
        )
        if funds_ledgers_one
        else funds_ledgers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funds_ledgers_one": funds_ledgers_one},
    }
    return res


async def post_funds_ledgers(db: Session, raw_data: schemas.PostFundsLedgers):
    user_id: int = raw_data.user_id
    transaction_type: str = raw_data.transaction_type
    amount: float = raw_data.amount
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "transaction_type": transaction_type,
    }
    new_funds_ledgers = models.FundsLedgers(**record_to_be_added)
    db.add(new_funds_ledgers)
    db.commit()
    # db.refresh(new_funds_ledgers)
    funds_ledgers_inserted_record = new_funds_ledgers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funds_ledgers_inserted_record": funds_ledgers_inserted_record},
    }
    return res


async def get_holdings_id(db: Session, id: int):

    query = db.query(models.Holdings)
    query = query.filter(and_(models.Holdings.id == id))

    holdings_one = query.first()

    holdings_one = (
        (
            holdings_one.to_dict()
            if hasattr(holdings_one, "to_dict")
            else vars(holdings_one)
        )
        if holdings_one
        else holdings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"holdings_one": holdings_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    hashed_password: str = raw_data.hashed_password
    pan_number: str = raw_data.pan_number
    account_status: str = raw_data.account_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "pan_number": pan_number,
        "created_at_dt": created_at_dt,
        "account_status": account_status,
        "hashed_password": hashed_password,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_holdings(db: Session, raw_data: schemas.PostHoldings):
    user_id: int = raw_data.user_id
    instrument_id: int = raw_data.instrument_id
    quantity: int = raw_data.quantity
    average_buy_price: float = raw_data.average_buy_price
    is_delivery: int = raw_data.is_delivery
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "quantity": quantity,
        "is_delivery": is_delivery,
        "created_at_dt": created_at_dt,
        "instrument_id": instrument_id,
        "average_buy_price": average_buy_price,
    }
    new_holdings = models.Holdings(**record_to_be_added)
    db.add(new_holdings)
    db.commit()
    # db.refresh(new_holdings)
    holdings_inserted_record = new_holdings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"holdings_inserted_record": holdings_inserted_record},
    }
    return res


async def post_instruments(db: Session, raw_data: schemas.PostInstruments):
    ticker_symbol: str = raw_data.ticker_symbol
    exchange: str = raw_data.exchange
    instrument_type: str = raw_data.instrument_type
    last_traded_price: float = raw_data.last_traded_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "exchange": exchange,
        "created_at_dt": created_at_dt,
        "ticker_symbol": ticker_symbol,
        "instrument_type": instrument_type,
        "last_traded_price": last_traded_price,
    }
    new_instruments = models.Instruments(**record_to_be_added)
    db.add(new_instruments)
    db.commit()
    # db.refresh(new_instruments)
    instruments_inserted_record = new_instruments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instruments_inserted_record": instruments_inserted_record},
    }
    return res


async def put_funds_ledgers_id(db: Session, raw_data: schemas.PutFundsLedgersId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    transaction_type: str = raw_data.transaction_type
    amount: float = raw_data.amount
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.FundsLedgers)
    query = query.filter(and_(models.FundsLedgers.id == id))
    funds_ledgers_edited_record = query.first()

    if funds_ledgers_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "transaction_type": transaction_type,
        }.items():
            setattr(funds_ledgers_edited_record, key, value)

        db.commit()

        # db.refresh(funds_ledgers_edited_record)

        funds_ledgers_edited_record = (
            funds_ledgers_edited_record.to_dict()
            if hasattr(funds_ledgers_edited_record, "to_dict")
            else vars(funds_ledgers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funds_ledgers_edited_record": funds_ledgers_edited_record},
    }
    return res


async def put_holdings_id(db: Session, raw_data: schemas.PutHoldingsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    instrument_id: int = raw_data.instrument_id
    quantity: int = raw_data.quantity
    average_buy_price: float = raw_data.average_buy_price
    is_delivery: int = raw_data.is_delivery
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Holdings)
    query = query.filter(and_(models.Holdings.id == id))
    holdings_edited_record = query.first()

    if holdings_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "quantity": quantity,
            "is_delivery": is_delivery,
            "created_at_dt": created_at_dt,
            "instrument_id": instrument_id,
            "average_buy_price": average_buy_price,
        }.items():
            setattr(holdings_edited_record, key, value)

        db.commit()

        # db.refresh(holdings_edited_record)

        holdings_edited_record = (
            holdings_edited_record.to_dict()
            if hasattr(holdings_edited_record, "to_dict")
            else vars(holdings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"holdings_edited_record": holdings_edited_record},
    }
    return res


async def delete_holdings_id(db: Session, id: int):

    query = db.query(models.Holdings)
    query = query.filter(and_(models.Holdings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        holdings_deleted = record_to_delete.to_dict()
    else:
        holdings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"holdings_deleted": holdings_deleted},
    }
    return res


async def put_trades_id(db: Session, raw_data: schemas.PutTradesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    instrument_id: int = raw_data.instrument_id
    transaction_type: str = raw_data.transaction_type
    executed_price: float = raw_data.executed_price
    executed_quantity: int = raw_data.executed_quantity
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Trades)
    query = query.filter(and_(models.Trades.id == id))
    trades_edited_record = query.first()

    if trades_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "instrument_id": instrument_id,
            "executed_price": executed_price,
            "transaction_type": transaction_type,
            "executed_quantity": executed_quantity,
        }.items():
            setattr(trades_edited_record, key, value)

        db.commit()

        # db.refresh(trades_edited_record)

        trades_edited_record = (
            trades_edited_record.to_dict()
            if hasattr(trades_edited_record, "to_dict")
            else vars(trades_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trades_edited_record": trades_edited_record},
    }
    return res


async def delete_trades_id(db: Session, id: int):

    query = db.query(models.Trades)
    query = query.filter(and_(models.Trades.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trades_deleted = record_to_delete.to_dict()
    else:
        trades_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trades_deleted": trades_deleted},
    }
    return res


async def put_instruments_id(db: Session, raw_data: schemas.PutInstrumentsId):
    id: int = raw_data.id
    ticker_symbol: str = raw_data.ticker_symbol
    exchange: str = raw_data.exchange
    instrument_type: str = raw_data.instrument_type
    last_traded_price: float = raw_data.last_traded_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Instruments)
    query = query.filter(and_(models.Instruments.id == id))
    instruments_edited_record = query.first()

    if instruments_edited_record:
        for key, value in {
            "id": id,
            "exchange": exchange,
            "created_at_dt": created_at_dt,
            "ticker_symbol": ticker_symbol,
            "instrument_type": instrument_type,
            "last_traded_price": last_traded_price,
        }.items():
            setattr(instruments_edited_record, key, value)

        db.commit()

        # db.refresh(instruments_edited_record)

        instruments_edited_record = (
            instruments_edited_record.to_dict()
            if hasattr(instruments_edited_record, "to_dict")
            else vars(instruments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instruments_edited_record": instruments_edited_record},
    }
    return res


async def delete_instruments_id(db: Session, id: int):

    query = db.query(models.Instruments)
    query = query.filter(and_(models.Instruments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        instruments_deleted = record_to_delete.to_dict()
    else:
        instruments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instruments_deleted": instruments_deleted},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_funds_ledgers_id(db: Session, id: int):

    query = db.query(models.FundsLedgers)
    query = query.filter(and_(models.FundsLedgers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        funds_ledgers_deleted = record_to_delete.to_dict()
    else:
        funds_ledgers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"funds_ledgers_deleted": funds_ledgers_deleted},
    }
    return res
