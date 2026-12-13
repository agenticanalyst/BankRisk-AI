from typing import Optional, Literal

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Customer


router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)


# ==========================================
# PYDANTIC SCHEMAS
# ==========================================

class CustomerCreate(BaseModel):

    name: str = Field(min_length=2, max_length=100)
    age: Optional[int] = Field(default=None, ge=0, le=120)
    income: Optional[float] = Field(default=None, ge=0)
    credit_score: Optional[int] = Field(default=None, ge=300, le=900)
    loan_amount: Optional[float] = Field(default=None, ge=0)
    existing_debt: Optional[float] = Field(default=None, ge=0)
    employment_years: Optional[float] = Field(default=None, ge=0)
    previous_default: Optional[bool] = None
    risk_level: Optional[str] = Field(default=None, max_length=20)


class CustomerUpdate(BaseModel):

    name: str = Field(min_length=2, max_length=100)
    age: Optional[int] = Field(default=None, ge=0, le=120)
    income: Optional[float] = Field(default=None, ge=0)
    credit_score: Optional[int] = Field(default=None, ge=300, le=900)
    loan_amount: Optional[float] = Field(default=None, ge=0)
    existing_debt: Optional[float] = Field(default=None, ge=0)
    employment_years: Optional[float] = Field(default=None, ge=0)
    previous_default: Optional[bool] = None
    risk_level: Optional[str] = Field(default=None, max_length=20)


class CustomerPatch(BaseModel):

    name: Optional[str] = Field(default=None, min_length=2, max_length=100)
    age: Optional[int] = Field(default=None, ge=0, le=120)
    income: Optional[float] = Field(default=None, ge=0)
    credit_score: Optional[int] = Field(default=None, ge=300, le=900)
    loan_amount: Optional[float] = Field(default=None, ge=0)
    existing_debt: Optional[float] = Field(default=None, ge=0)
    employment_years: Optional[float] = Field(default=None, ge=0)
    previous_default: Optional[bool] = None
    risk_level: Optional[str] = Field(default=None, max_length=20)


class CustomerResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    age: Optional[int] = None
    income: Optional[float] = None
    credit_score: Optional[int] = None
    loan_amount: Optional[float] = None
    existing_debt: Optional[float] = None
    employment_years: Optional[float] = None
    previous_default: Optional[bool] = None
    risk_level: Optional[str] = None


# ==========================================
# 1. GET ALL CUSTOMERS
# Pagination + Filtering + Sorting
# ==========================================

@router.get("/", response_model=dict)
def get_customers(

    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=100),

    name: Optional[str] = Query(default=None),
    risk_level: Optional[str] = Query(default=None),

    min_income: Optional[float] = Query(default=None, ge=0),
    max_income: Optional[float] = Query(default=None, ge=0),

    min_credit_score: Optional[int] = Query(default=None, ge=300, le=900),
    max_credit_score: Optional[int] = Query(default=None, ge=300, le=900),

    sort_by: str = Query(default="id"),
    sort_order: Literal["asc", "desc"] = "asc",

    db: Session = Depends(get_db)

):

    allowed_sort_fields = [
        "id",
        "name",
        "age",
        "income",
        "credit_score",
        "loan_amount",
        "risk_level"
    ]

    if sort_by not in allowed_sort_fields:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid sort field. Allowed fields: {allowed_sort_fields}"
        )

    if min_income is not None and max_income is not None:
        if min_income > max_income:
            raise HTTPException(
                status_code=422,
                detail="min_income cannot be greater than max_income"
            )

    if min_credit_score is not None and max_credit_score is not None:
        if min_credit_score > max_credit_score:
            raise HTTPException(
                status_code=422,
                detail="min_credit_score cannot be greater than max_credit_score"
            )

    query = db.query(Customer)

    # Name filtering
    if name:
        query = query.filter(Customer.name.ilike(f"%{name}%"))

    # Risk level filtering
    if risk_level:
        query = query.filter(
            Customer.risk_level.ilike(risk_level)
        )

    # Income filtering
    if min_income is not None:
        query = query.filter(Customer.income >= min_income)

    if max_income is not None:
        query = query.filter(Customer.income <= max_income)

    # Credit score filtering
    if min_credit_score is not None:
        query = query.filter(
            Customer.credit_score >= min_credit_score
        )

    if max_credit_score is not None:
        query = query.filter(
            Customer.credit_score <= max_credit_score
        )

    # Total records after filtering
    total_records = query.count()

    # Sorting
    sort_column = getattr(Customer, sort_by)

    if sort_order == "desc":
        query = query.order_by(sort_column.desc())
    else:
        query = query.order_by(sort_column.asc())

    # Pagination
    offset = (page - 1) * limit

    customers = (
        query
        .offset(offset)
        .limit(limit)
        .all()
    )

    total_pages = (total_records + limit - 1) // limit

    return {
        "success": True,
        "page": page,
        "limit": limit,
        "total_records": total_records,
        "total_pages": total_pages,
        "customers": [
            CustomerResponse.model_validate(customer)
            for customer in customers
        ]
    }


# ==========================================
# 2. GET CUSTOMER BY ID
# ==========================================

@router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer_by_id(

    customer_id: int,
    db: Session = Depends(get_db)

):

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer


# ==========================================
# 3. CREATE CUSTOMER
# ==========================================

@router.post(
    "/",
    response_model=CustomerResponse,
    status_code=status.HTTP_201_CREATED
)
def create_customer(

    customer_data: CustomerCreate,
    db: Session = Depends(get_db)

):

    new_customer = Customer(
        **customer_data.model_dump()
    )

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return new_customer


# ==========================================
# 4. UPDATE COMPLETE CUSTOMER (PUT)
# ==========================================

@router.put("/{customer_id}", response_model=CustomerResponse)
def update_customer(

    customer_id: int,
    customer_data: CustomerUpdate,
    db: Session = Depends(get_db)

):

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    update_data = customer_data.model_dump()

    for key, value in update_data.items():
        setattr(customer, key, value)

    db.commit()
    db.refresh(customer)

    return customer


# ==========================================
# 5. PARTIAL UPDATE CUSTOMER (PATCH)
# ==========================================

@router.patch("/{customer_id}", response_model=CustomerResponse)
def patch_customer(

    customer_id: int,
    customer_data: CustomerPatch,
    db: Session = Depends(get_db)

):

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    update_data = customer_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(customer, key, value)

    db.commit()
    db.refresh(customer)

    return customer


# ==========================================
# 6. DELETE CUSTOMER
# ==========================================

@router.delete("/{customer_id}")
def delete_customer(

    customer_id: int,
    db: Session = Depends(get_db)

):

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    db.delete(customer)
    db.commit()

    return {
        "success": True,
        "message": "Customer deleted successfully",
        "customer_id": customer_id
    }