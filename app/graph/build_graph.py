from neo4j import GraphDatabase
from database.connection import SessionLocal
from database.models import Employee
from database.models import Customer

driver=GraphDatabase.driver(

    "bolt://localhost:7687",

    auth=(

        "neo4j",

        "123456abc"

    )

)

db=SessionLocal()

employees=db.query(

    Employee

).all()

customers=db.query(

    Customer

).all()

with driver.session() as session:

    for emp in employees:

        for cus in customers:

            if emp.phone==cus.phone:

                session.run(

                    """
                    MERGE (e:Employee {

                        name:$emp

                    })

                    MERGE (c:Customer {

                        name:$cus

                    })

                    MERGE (e)-[:SAME_PHONE]->(c)
                    """,

                    emp=emp.name,

                    cus=cus.name

                )

print(

    "GRAPH RELATIONSHIPS BUILT"

)