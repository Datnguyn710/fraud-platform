from fastapi import APIRouter
from email_validator import validate_email
import tldextract
import re

router = APIRouter()

DISPOSABLE_DOMAINS = {

    "mailinator.com",
    "10minutemail.com",
    "guerrillamail.com",
    "tempmail.com"

}

def clean_phone(phone):

    if not phone:
        return ""

    return re.sub(
        r"\D",
        "",
        str(phone)
    )

def normalize_email(email):

    if not email:
        return None

    try:

        valid = validate_email(
            email,
            check_deliverability=False
        )

        return valid.normalized

    except:

        return None

def extract_domain(email):

    if not email:
        return ""

    return email.split("@")[-1].lower()

@router.get("/osint/email/{email}")

def email_lookup(email:str):

    normalized = normalize_email(
        email
    )

    if normalized is None:

        return {

            "valid":False

        }

    domain = extract_domain(
        normalized
    )

    ext = tldextract.extract(
        domain
    )

    root_domain = (

        ext.domain
        +
        "."
        +
        ext.suffix

    )

    disposable = (

        root_domain
        in
        DISPOSABLE_DOMAINS

    )

    score = 0

    reasons = []

    if disposable:

        score += 80

        reasons.append(
            "disposable_email"
        )

    if root_domain in [

        "gmail.com",
        "yahoo.com",
        "hotmail.com"

    ]:

        score += 20

        reasons.append(
            "personal_email"
        )

    return {

        "email":normalized,

        "domain":root_domain,

        "risk_score":score,

        "signals":reasons

    }

@router.get("/osint/phone/{phone}")

def phone_lookup(phone:str):

    cleaned = clean_phone(
        phone
    )

    country = "UNKNOWN"

    if cleaned.startswith("84"):

        country = "VN"

    return {

        "phone":cleaned,

        "country":country,

        "length":len(cleaned)

    }