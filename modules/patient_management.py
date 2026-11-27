"""Patient-management entry points for Streamlit views."""

from services.patient_service import (
    get_own_notifications,
    get_own_profile,
    get_own_registrations,
    get_own_tokens,
    update_own_profile,
)

from services.registration_service import (
    create_patient,
    create_registration,
    delete_patient,
    delete_registration,
    get_all_camps,
    get_all_patients,
    get_all_registrations,
    update_patient,
    update_registration,
)

__all__ = [
    "create_patient",
    "create_registration",
    "delete_patient",
    "delete_registration",
    "get_all_camps",
    "get_all_patients",
    "get_all_registrations",
    "get_own_notifications",
    "get_own_profile",
    "get_own_registrations",
    "get_own_tokens",
    "update_patient",
    "update_registration",
    "update_own_profile",
]