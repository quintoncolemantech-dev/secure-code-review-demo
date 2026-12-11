import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from records import Forbidden, get_record, get_record_vulnerable  # noqa: E402


def test_vulnerable_version_leaks_other_patients_record():
    # Reproduces the defect: caregiver_a has no consent for patient 2, yet can read record 102.
    assert get_record_vulnerable("caregiver_a", 102)["patient_id"] == 2


def test_caregiver_can_read_consented_patient():
    assert get_record("caregiver_a", 101)["patient_id"] == 1


def test_caregiver_blocked_without_consent():
    with pytest.raises(Forbidden):
        get_record("caregiver_a", 102)


def test_unknown_caregiver_blocked():
    with pytest.raises(Forbidden):
        get_record("someone_else", 101)


def test_missing_record():
    with pytest.raises(KeyError):
        get_record("caregiver_a", 999)
