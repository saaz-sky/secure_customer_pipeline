import re


class DataPipelineError(Exception):
    """Raised when customer data or pipeline processing is invalid."""


def validate_record(record):
    """Normalize and validate one customer record."""
    cid = str(record.get("cid", "")).strip().upper()
    email = str(record.get("email", "")).strip().lower()
    pin = str(record.get("pin", "")).strip()

    try:
        spend = float(record.get("spend", 0))
    except (TypeError, ValueError) as exc:
        raise DataPipelineError("Spend must be a number.") from exc

    if not re.fullmatch(r"C[0-9]{3}", cid):
        raise DataPipelineError("CID must look like C101.")
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[A-Za-z]{2,}", email):
        raise DataPipelineError("Invalid email address.")
    if not re.fullmatch(r"[0-9]{6}", pin):
        raise DataPipelineError("Pincode must contain exactly 6 digits.")
    if spend < 0:
        raise DataPipelineError("Spend cannot be negative.")

    return {"cid": cid, "email": email, "pin": pin, "spend": spend}
