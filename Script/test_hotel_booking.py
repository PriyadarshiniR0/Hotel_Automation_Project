import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

from Pages.login_page import LoginPage
from Pages.search_hotel_display_page import SearchHotelDisplayPage
from Pages.search_hotel_pg import SearchHotelPage
from Pages.book_now_page import Book_Now_Page
from Pages.booked_itinerary import Booked_Itinerary

from utils.excel_reader import get_test_data


test_data = get_test_data(
    r"C:\Users\priya\PycharmProjects\Hotel_AutomationProject\Data\test_case.xlsx",
    "Sheet1"
)


@pytest.mark.parametrize(
    "url,username,password,location,hotels,room_type,no_rooms,checkin_date,checkout_date,"
    "adult_room,child_room,first_name,last_name,billing_add,credit_card_no,credit_card_type,"
    "expiry_date_month,expiry_date_year,vv_number,title",
    test_data
)
def test_search_hotels(driver, url, username, password, location, hotels, room_type, no_rooms,
                       checkin_date, checkout_date, adult_room, child_room,
                       first_name, last_name, billing_add, credit_card_no, credit_card_type,
                       expiry_date_month, expiry_date_year, vv_number, title):

    driver.get(url)

    # ✅ Ensure proper date formatting
    if hasattr(checkin_date, "strftime"):
        checkin_date = checkin_date.strftime("%d/%m/%Y")
    if hasattr(checkout_date, "strftime"):
        checkout_date = checkout_date.strftime("%d/%m/%Y")

    # -------- Login ----------
    login = LoginPage(driver)
    login.login(username, password)

    # -------- Search Hotel ----------
    search_page = SearchHotelPage(driver)
    search_page.search_hotel(location, hotels, room_type, no_rooms,
                             checkin_date, checkout_date, adult_room, child_room)

    # ✅ wait for next page and assert
    WebDriverWait(driver, 10).until(
        ec.presence_of_element_located((By.ID, "radiobutton_0"))
    )
    assert driver.find_element(By.ID, "radiobutton_0").is_displayed()

    # -------- Display Page ----------
    search_page.verify_title_select_hotel()
    display_page = SearchHotelDisplayPage(driver)
    display_page.display_hotel_location(location)
    display_page.display_hotel_check_in_out(checkin_date, checkout_date)
    display_page.display_hotel_no_room(no_rooms)
    display_page.display_room_type(room_type)
    display_page.display_verify_price_continue(no_rooms)

    # -------- Book Now Page ----------
    book_now_page = Book_Now_Page(driver)
    display_page.verify_title_book_a_hotel()

    book_now_page.book_now_details(first_name, last_name, billing_add,
                                   credit_card_no, credit_card_type,
                                   expiry_date_month, expiry_date_year, vv_number)
    book_now_page.verify_order_num_generated()

    # ✅ confirmation page check
    display_page.verify_title_booking_confirmation()

    # -------- Itinerary ----------
    booked_itinerary = Booked_Itinerary(driver)
    booked_itinerary.my_itinerary_click()
    book_now_page.search_verify()

    # Cancel and verify
    book_now_page.cancel_order()
    book_now_page.book_now_button(title)

    # ------------------------------------ Second Booking ------------------------------------
    driver.get(url)

    # Login again
    login.login(username, password)

    # Search again
    search_page.search_hotel(location, hotels, room_type, no_rooms,
                             checkin_date, checkout_date, adult_room, child_room)

    # ✅ wait again
    WebDriverWait(driver, 10).until(
        ec.presence_of_element_located((By.ID, "radiobutton_0"))
    )
    book_now_page.select_hotel_detail()

    # Display Page validation again
    display_page.display_hotel_location(location)
    display_page.display_hotel_check_in_out(checkin_date, checkout_date)
    display_page.display_hotel_no_room(no_rooms)
    display_page.display_room_type(room_type)
    display_page.display_verify_price_continue(no_rooms)

    # Book Now again
    book_now_page.book_hotel_page_detail()
    book_now_page.final_billed_price_verify()
    book_now_page.book_now_details(first_name, last_name, billing_add,
                                   credit_card_no, credit_card_type,
                                   expiry_date_month, expiry_date_year, vv_number)
    book_now_page.verify_order_num_generated()

    # Final itinerary check
    booked_itinerary.my_itinerary_click()
    book_now_page.search_verify()
    book_now_page.book_now_button(title)

