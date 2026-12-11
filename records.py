"""A tiny caregiver records service, before and after an AI-assisted security review.

All data is synthetic.
"""


class Forbidden(Exception):
    pass


# Synthetic data: patients and their records
RECORDS = {
    101: {"patient_id": 1, "note": "Blood pressure check: normal"},
    102: {"patient_id": 2, "note": "Flu shot given"},
}

# Which caregiver may read which patient's records (an active consent)
CONSENTS = {("caregiver_a", 1)}


def get_record_vulnerable(user_id: str, record_id: int) -> dict:
    """BEFORE: any signed-in caregiver can read any patient's record (broken access control, OWASP A01)."""
    return RECORDS[record_id]


def get_record(user_id: str, record_id: int) -> dict:
    """AFTER: the caregiver must hold an active consent for that record's patient."""
    record = RECORDS.get(record_id)
    if record is None:
        raise KeyError(record_id)
    if (user_id, record["patient_id"]) not in CONSENTS:
        raise Forbidden("No active consent for this patient")
    return record
