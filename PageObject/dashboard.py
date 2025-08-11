import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class dashboard:
    def __init__(self,driver,logger):
        self.driver=driver
        self.logger=logger


    #locators
    driver_dropdown=(By.CSS_SELECTOR,".dropdown-trigger")
    driver_distance=(By.XPATH,"//div[normalize-space()='All drivers']")
    search_field=(By.CSS_SELECTOR, "input.search-input")

    #action method:

    def driver_by_distance(self):
        dpdown=WebDriverWait(self.driver,50).until(EC.element_to_be_clickable(dashboard.driver_dropdown))
        dpdown.click()
        time.sleep(4)

        driver_option=WebDriverWait(self.driver,50).until(EC.element_to_be_clickable(dashboard.driver_distance))
        driver_option.click()
        time.sleep(4)

        search=WebDriverWait(self.driver,30).until(EC.visibility_of_element_located(dashboard.search_field))
        search.send_keys("showri")
        time.sleep(2)
        search.clear()   #clear() method used to clear the input field
        time.sleep(2)

