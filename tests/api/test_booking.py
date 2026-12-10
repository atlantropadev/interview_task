from typing import Any

import pytest

from interview_task.api_client import BookingClient

pytestmark = pytest.mark.api


@pytest.fixture(scope="module")
def booking_id(booking_client: BookingClient, booking_payload: dict[str, Any]) -> int:
    return booking_client.create_booking(booking_payload).json()["bookingid"]


def test_list_bookings(booking_client: BookingClient) -> None:
    response = booking_client.list_bookings()
    assert response.ok
    assert all("bookingid" in item for item in response.json())


@pytest.mark.parametrize(
    "filters",
    [{"firstname": "Jane"}, {"lastname": "Tester"}, {"firstname": "Jane", "lastname": "Tester"}],
)
def test_filter_bookings_by_name(
    booking_client: BookingClient, booking_id: int, filters: dict[str, str]
) -> None:
    response = booking_client.list_bookings(**filters)
    assert response.ok
    assert booking_id in [item["bookingid"] for item in response.json()]


def test_create_and_get_booking(
    booking_client: BookingClient, booking_payload: dict[str, Any]
) -> None:
    created = booking_client.create_booking(booking_payload)
    assert created.ok
    booking_id = created.json()["bookingid"]

    fetched = booking_client.get_booking(booking_id)
    assert fetched.ok
    assert fetched.json() == booking_payload


def test_update_booking(
    booking_client: BookingClient, booking_payload: dict[str, Any], token: str
) -> None:
    booking_id = booking_client.create_booking(booking_payload).json()["bookingid"]
    updated_payload = booking_payload | {"firstname": "John"}

    response = booking_client.update_booking(booking_id, updated_payload, token)
    assert response.ok
    assert response.json()["firstname"] == "John"


def test_update_booking_leaves_other_bookings_untouched(
    booking_client: BookingClient, booking_payload: dict[str, Any], token: str
) -> None:
    first_id = booking_client.create_booking(booking_payload).json()["bookingid"]
    second_id = booking_client.create_booking(booking_payload).json()["bookingid"]

    extended_stay = booking_payload.copy()
    extended_stay["bookingdates"]["checkout"] = "2026-01-10"
    assert booking_client.update_booking(second_id, extended_stay, token).ok

    assert booking_client.get_booking(second_id).json() == extended_stay
    assert booking_client.get_booking(first_id).json() == booking_payload


def test_delete_booking(
    booking_client: BookingClient, booking_payload: dict[str, Any], token: str
) -> None:
    booking_id = booking_client.create_booking(booking_payload).json()["bookingid"]

    assert booking_client.delete_booking(booking_id, token).status == 201
    assert booking_client.get_booking(booking_id).status == 404


def test_auth_with_invalid_credentials_returns_no_token(booking_client: BookingClient) -> None:
    assert booking_client.create_token("admin", "wrong") == ""
