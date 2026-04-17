from constants import BASE_URL


class TestBookings:

    def test_create_booking(self, auth_session, booking_data):
        # Создаём бронирование
        create_booking = auth_session.post(
            f"{BASE_URL}/booking",
            json=booking_data
        )
        assert create_booking.status_code == 200, "Ошибка при создании брони"

        response_json = create_booking.json()
        booking_id = response_json.get("bookingid")

        assert booking_id is not None, "Идентификатор брони не найден"
        assert response_json["booking"]["firstname"] == booking_data["firstname"]
        assert response_json["booking"]["totalprice"] == booking_data["totalprice"]

        # Проверка получения
        get_booking = auth_session.get(f"{BASE_URL}/booking/{booking_id}")
        assert get_booking.status_code == 200
        assert get_booking.json()["lastname"] == booking_data["lastname"]

        # Удаление
        deleted_booking = auth_session.delete(f"{BASE_URL}/booking/{booking_id}")
        assert deleted_booking.status_code == 201

        # Проверка удаления
        get_booking = auth_session.get(f"{BASE_URL}/booking/{booking_id}")
        assert get_booking.status_code == 404