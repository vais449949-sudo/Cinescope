import requests
from constants import BASE_URL

class TestBookingPut:
    def test_put_update_booking(self, auth_session, booking_data):
        # Делаем бронь
        create = auth_session.post(f"{BASE_URL}/booking", json=booking_data)
        booking_id = create.json()["bookingid"]
        # обновляем данные
        updated_data = {
            "firstname" : "John",
            "lastname" : "Wick",
            "totalprice" : 999999,
            "depositpaid" : False,
            "bookingdates" : {
                "checkin" : "2025-01-01",
                "checkout" : "2025-01-10"
            },
            "additionalneeds" : "Gun training"
        }
        # делаем ПУТ запрос
        response = auth_session.put(
            f"{BASE_URL}/booking/{booking_id}",
            json = updated_data
        )
        assert response.status_code == 200

        #делаем проверку через ГЕТ
        get = auth_session.get(f"{BASE_URL}/booking/{booking_id}")
        data = get.json()
        assert data["firstname"] == "John"
        assert data["lastname"] == "Wick"
        assert data["totalprice"] == 999999
        assert data["additionalneeds"] == "Gun training"



class TestBookingPatch:

    def test_patch_booking(self, auth_session, booking_data):

        create = auth_session.post(f"{BASE_URL}/booking", json=booking_data)
        booking_id = create.json()["bookingid"]

        original_lastname = booking_data["lastname"]

        patch_data = {
            "firstname": "UpdatedName",
            "additionalneeds": "Tea"
        }

        response = auth_session.patch(
            f"{BASE_URL}/booking/{booking_id}",
            json=patch_data
        )

        assert response.status_code == 200

        get = auth_session.get(f"{BASE_URL}/booking/{booking_id}")
        data = get.json()

        # изменилось
        assert data["firstname"] == "UpdatedName"
        assert data["additionalneeds"] == "Tea"

        # НЕ изменилось
        assert data["lastname"] == original_lastname


class TestBookingNegative:

    def test_create_booking_invalid_data(self, auth_session):

        bad_data = {
            "firstname": 123,  # ошибка
            "lastname": None,
            "totalprice": "text",  # ошибка
        }

        response = auth_session.post(f"{BASE_URL}/booking", json=bad_data)

        assert response.status_code == 400

    def test_get_nonexistent_booking(self, auth_session):
        response = auth_session.get(f"{BASE_URL}/booking/99999999")

        assert response.status_code == 404

    def test_delete_without_auth(self, booking_data):
        session = requests.Session()

        create = session.post(f"{BASE_URL}/booking", json=booking_data)
        booking_id = create.json()["bookingid"]

        response = session.delete(f"{BASE_URL}/booking/{booking_id}")

        assert response.status_code in [401, 403]

    def test_patch_empty_body(self, auth_session, booking_data):
        create = auth_session.post(f"{BASE_URL}/booking", json=booking_data)
        booking_id = create.json()["bookingid"]

        response = auth_session.patch(
            f"{BASE_URL}/booking/{booking_id}",
            json={}
        )

        assert response.status_code in [400, 405]
