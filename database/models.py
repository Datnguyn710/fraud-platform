from sqlalchemy import Column,Integer,String,Float
from database.connection import Base


class Employee(Base):

    __tablename__="employees"

    id=Column(Integer,primary_key=True,index=True)

    employee_code=Column(String)

    name=Column(String)

    phone=Column(String)

    email=Column(String)

    address=Column(String)

    province=Column(String)

    bank_account=Column(String)

    relative_name=Column(String)

    relative_phone=Column(String)


class Customer(Base):

    __tablename__="customers"

    id=Column(Integer,primary_key=True,index=True)

    customer_code=Column(String)

    name=Column(String)

    phone=Column(String)

    email=Column(String)

    address=Column(String)

    province=Column(String)

    bank_account=Column(String)


class FraudCase(Base):

    __tablename__="fraud_cases"

    id=Column(Integer,primary_key=True,index=True)

    employee_name=Column(String)

    customer_name=Column(String)

    score=Column(Integer)

    risk=Column(String)

    reasons=Column(String)


class User(Base):

    __tablename__="users"

    id=Column(Integer,primary_key=True,index=True)

    username=Column(String,unique=True)

    password_hash=Column(String)

    role=Column(String,default="viewer")