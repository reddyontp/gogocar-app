import time

from PageObject.Dispatch import Dispatch
from PageObject.Homescreen import Homescreen
from PageObject.Loginpage import Loginpage
from PageObject.Rides import Rides
from PageObject.dashboard import dashboard
from TestUtilities.BaseClass import BaseClass


class TestHomescreen(BaseClass):
    def test_homescreen(self):
        logger = self.getlogger()

        time.sleep(4)
    #login page
        loginpage = Loginpage(self.driver, logger)
        loginpage.usernameinput()
        loginpage.passwordinput()
        loginpage.click_on_login()
        logger.info("clicked on login button successfully")

        time.sleep(2)

    #Home screen
        homescreen = Homescreen(self.driver, logger)
        homescreen.click_on_Dropdown()
        logger.info("successfully clicked on dropdownoption")
        logger.info(" successfully select option from dropdwon list")

    #Dashboard screen
        Dashboard=dashboard(self.driver,logger)
        Dashboard.driver_by_distance()
        logger.info("Successfully selected the drivers from dropdown list")
        logger.info("successfully entered the input text in the search field")
        logger.info("successfully clear the input text from search input field")

    #dispatch screen
        dispatch=Dispatch(self.driver,logger)
        dispatch.click_on_dispatch()
        logger.info("successfully clicked on Dispatch option")
        logger.info("Successfully booked a ride for customer")

    #Rides screen
        rides=Rides(self.driver,logger)
        rides.ridespage()
        logger.info("successfully clicked on rides button")








