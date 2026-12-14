# ============================================================
# PROJECT: HOUSE SALES MANAGEMENT SYSTEM
# TECHNOLOGIES: FASTAPI + JWT + PANDAS + CSV + CRUD
# DATASET: kc_house_data.csv
# ============================================================


# ============================================================
# Q1: IMPORT REQUIRED LIBRARIES
# ============================================================
# Requirements:
# 1. Import FastAPI for REST API development.
# 2. Import Pydantic for data validation.
# 3. Import JWT for token generation and validation.
# 4. Import datetime for token expiration.
# 5. Import Pandas for CSV data loading.
# 6. Import HTTPBearer for authentication.
# 7. Import Path for checking file paths.
# ============================================================

from fastapi import FastAPI, HTTPException, Depends, Query
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone
from pathlib import Path
import pandas as pd


# ============================================================
# Q2: CREATE A FASTAPI APPLICATION
# ============================================================
# Requirements:
# 1. Create an instance of FastAPI.
# 2. Set the application title.
# 3. Provide the application description and version.
# ============================================================

app = FastAPI(
    title="House Sales Management API",
    description="House Sales CRUD API with JWT Authentication",
    version="1.0.0"
)


# ============================================================
# Q3: CONFIGURE JWT AUTHENTICATION
# ============================================================
# Requirements:
# 1. Define a secret key.
# 2. Use the HS256 signing algorithm.
# 3. Set the token expiration time to 5 minutes.
# 4. Configure HTTPBearer authentication.
# ============================================================

SECRET_KEY = "mysecretkey"

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE = timedelta(minutes=5)

security = HTTPBearer(auto_error=False)


# ============================================================
# Q4: CREATE PYDANTIC MODELS
# ============================================================
# Scenario:
# The company wants to validate house details and login
# credentials before processing API requests.
#
# Requirements:
# 1. Create a House model using BaseModel.
# 2. Include ID, price, bedrooms, bathrooms, living area,
#    floors, construction year and zipcode.
# 3. Validate numerical values using Field.
# 4. Create a Login model with username and password.
# ============================================================

class House(BaseModel):

    id: int = Field(gt=0)
    price: float = Field(gt=0)
    bedrooms: int = Field(ge=0)
    bathrooms: float = Field(ge=0)
    sqft_living: int = Field(gt=0)
    floors: float = Field(gt=0)
    yr_built: int
    zipcode: int


class Login(BaseModel):

    username: str
    password: str


# ============================================================
# Q5: LOAD CSV DATASET AND CREATE TEMPORARY DATABASE
# ============================================================
# Scenario:
# The company stores existing house sales records in
# a CSV file named kc_house_data.csv.
#
# Requirements:
# 1. Specify the correct CSV file path.
# 2. Check whether the CSV file exists.
# 3. Load the dataset using Pandas.
# 4. Sort the records based on the sale date.
# 5. Remove duplicate house IDs.
# 6. Keep the latest sale record for each house.
# 7. Select the required columns.
# 8. Convert the records into a Python list.
# ============================================================

# CSV FILE PATH
# Change this path if your CSV is in another folder.

CSV_PATH = Path(
    r"C:\Users\narah\Downloads\kc_house_data.csv"
)

# Check whether the CSV file exists

if not CSV_PATH.is_file():

    raise FileNotFoundError(
        f"CSV file not found: {CSV_PATH}\n"
        "Please provide the correct CSV file path."
    )

# Load CSV dataset

df = pd.read_csv(CSV_PATH)

# Display original dataset information

print("Dataset loaded successfully")

print("Original dataset shape:", df.shape)

# Remove duplicate house IDs

df = df.sort_values("date").drop_duplicates(
    subset="id",
    keep="last"
)

# Select required columns

columns = [
    "id",
    "price",
    "bedrooms",
    "bathrooms",
    "sqft_living",
    "floors",
    "yr_built",
    "zipcode"
]

# Convert dataset records into House objects

houses = [
    House(**row)
    for row in df[columns].to_dict("records")
]

print("Total unique house records:", len(houses))


# ============================================================
# Q6: CREATE JWT ACCESS TOKEN
# ============================================================
# Scenario:
# When a user successfully logs in, the application
# should generate a JWT access token.
#
# Requirements:
# 1. Create a function named create_access_token().
# 2. Accept user information as a dictionary.
# 3. Copy the dictionary.
# 4. Calculate the token expiration time.
# 5. Add expiration time to the payload.
# 6. Encode the token using the secret key and algorithm.
# 7. Return the generated JWT token.
# ============================================================

def create_access_token(data: dict):

    # Copy incoming data

    payload = data.copy()

    # Calculate expiration time

    expire = datetime.now(timezone.utc) + ACCESS_TOKEN_EXPIRE

    # Add expiration time to payload

    payload.update({"exp": expire})

    # Generate JWT token

    encoded_jwt = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return encoded_jwt


# ============================================================
# Q7: VALIDATE JWT ACCESS TOKEN
# ============================================================
# Scenario:
# Only authenticated users should access house records.
#
# Requirements:
# 1. Extract the token from the Authorization header.
# 2. Check whether the token is provided.
# 3. Decode the token using the secret key.
# 4. Validate the token signature and expiration time.
# 5. Extract the username.
# 6. Return the username if the token is valid.
# 7. Return HTTP 401 for invalid or expired tokens.
# 8. Handle JWT errors using try-except.
# ============================================================

def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    # Check whether the token exists

    if credentials is None:

        raise HTTPException(
            status_code=401,
            detail="Token required",
            headers={"WWW-Authenticate": "Bearer"}
        )

    try:

        # Extract token

        token = credentials.credentials

        # Decode JWT token

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        # Extract username

        username = payload.get("sub")

        # Validate username

        if username != "admin":

            raise JWTError("Invalid user")

        return username

    except JWTError:

        raise HTTPException(
            status_code=401,
            detail="Token expired or invalid",
            headers={"WWW-Authenticate": "Bearer"}
        )


# ============================================================
# Q8: CREATE A HOME API
# ============================================================
# Requirements:
# 1. Create a GET endpoint using "/".
# 2. Display a welcome message.
# 3. Display the project name.
# 4. Allow access without authentication.
# ============================================================

@app.get("/")
def home():

    return {
        "message": "Welcome to House Sales Management API",
        "technologies": "FastAPI + JWT + CSV + CRUD"
    }


# ============================================================
# Q9: CREATE A LOGIN API
# ============================================================
# Scenario:
# An administrator wants to log in to the house sales
# management system.
#
# Requirements:
# 1. Create a POST endpoint named "/login".
# 2. Accept username and password.
# 3. Validate the following credentials:
#       Username: admin
#       Password: admin123
# 4. Generate a JWT token for valid credentials.
# 5. Return the token type and expiration time.
# 6. Return HTTP 401 for invalid credentials.
# ============================================================

@app.post("/login")
def login(user: Login):

    # Validate username and password

    if user.username != "admin" or user.password != "admin123":

        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    # Generate access token

    access_token = create_access_token(
        data={"sub": user.username}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": "5 minutes"
    }


# ============================================================
# Q10: CREATE A NEW HOUSE RECORD (CREATE)
# ============================================================
# Scenario:
# An authorized administrator wants to add a new property
# to the house sales management system.
#
# Requirements:
# 1. Create a POST endpoint named "/houses".
# 2. Accept house details using the House model.
# 3. Validate the JWT token using Depends().
# 4. Check whether the house ID already exists.
# 5. Return HTTP 400 for duplicate IDs.
# 6. Add the new house to the list.
# 7. Return a success message and house details.
# 8. Return HTTP 201 for successful creation.
# ============================================================

@app.post("/houses", status_code=201)
def create_house(
    house: House,
    user: str = Depends(verify_token)
):

    # Check duplicate house ID

    for existing in houses:

        if existing.id == house.id:

            raise HTTPException(
                status_code=400,
                detail="House ID already exists"
            )

    # Add house to list

    houses.append(house)

    return {
        "message": "House created successfully",
        "data": house
    }


# ============================================================
# Q11: DISPLAY ALL HOUSE RECORDS (READ)
# ============================================================
# Scenario:
# An administrator wants to view the house records
# loaded from the CSV dataset.
#
# Requirements:
# 1. Create a GET endpoint named "/houses".
# 2. Validate the JWT access token.
# 3. Display the total number of house records.
# 4. Implement pagination using skip and limit.
# 5. Display 10 records by default.
# 6. Allow a maximum of 100 records per request.
# ============================================================

@app.get("/houses")
def get_all_houses(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    user: str = Depends(verify_token)
):

    return {
        "total_records": len(houses),
        "skip": skip,
        "limit": limit,
        "data": houses[skip:skip + limit]
    }


# ============================================================
# Q12: SEARCH FOR A PARTICULAR HOUSE (READ SINGLE)
# ============================================================
# Scenario:
# An administrator wants to retrieve the details of
# a particular house using its unique ID.
#
# Requirements:
# 1. Create a GET endpoint named "/houses/{house_id}".
# 2. Accept house_id as a path parameter.
# 3. Validate the JWT access token.
# 4. Search for the house using a loop.
# 5. Return house details if the ID exists.
# 6. Return HTTP 404 if the house is not found.
# ============================================================

@app.get("/houses/{house_id}")
def get_house(
    house_id: int,
    user: str = Depends(verify_token)
):

    for house in houses:

        if house.id == house_id:

            return house

    raise HTTPException(
        status_code=404,
        detail="House not found"
    )


# ============================================================
# Q13: UPDATE HOUSE DETAILS (UPDATE)
# ============================================================
# Scenario:
# An administrator wants to modify the price or other
# details of an existing property.
#
# Requirements:
# 1. Create a PUT endpoint named "/houses/{house_id}".
# 2. Accept house_id as a path parameter.
# 3. Accept updated details using the House model.
# 4. Validate the JWT access token.
# 5. Prevent modification of the original house ID.
# 6. Search for the house using enumerate().
# 7. Replace the existing record.
# 8. Return a success message and updated details.
# 9. Return HTTP 404 if the house does not exist.
# ============================================================

@app.put("/houses/{house_id}")
def update_house(
    house_id: int,
    updated: House,
    user: str = Depends(verify_token)
):

    # Prevent changing house ID

    if updated.id != house_id:

        raise HTTPException(
            status_code=400,
            detail="House ID cannot be changed"
        )

    # Search for existing house

    for index, house in enumerate(houses):

        if house.id == house_id:

            houses[index] = updated

            return {
                "message": "House updated successfully",
                "data": updated
            }

    raise HTTPException(
        status_code=404,
        detail="House not found"
    )


# ============================================================
# Q14: DELETE A HOUSE RECORD (DELETE)
# ============================================================
# Scenario:
# An administrator wants to remove an existing house
# from the house sales management system.
#
# Requirements:
# 1. Create a DELETE endpoint named "/houses/{house_id}".
# 2. Accept house_id as a path parameter.
# 3. Validate the JWT access token.
# 4. Search for the house using its ID.
# 5. Remove the record using pop().
# 6. Return the deleted house details.
# 7. Return a success message.
# 8. Return HTTP 404 if the house does not exist.
# ============================================================

@app.delete("/houses/{house_id}")
def delete_house(
    house_id: int,
    user: str = Depends(verify_token)
):

    for index, house in enumerate(houses):

        if house.id == house_id:

            deleted = houses.pop(index)

            return {
                "message": "House deleted successfully",
                "data": deleted
            }

    raise HTTPException(
        status_code=404,
        detail="House not found"
    )
