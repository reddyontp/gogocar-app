import time

from selenium.webdriver import Keys
from selenium.webdriver.common import keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Rides:
    def __init__(self,driver,logger):
        self.driver=driver
        self.logger=logger

    #locators of rides page objects
    rides_option=(By.XPATH,"(//span[contains(text(),'Rides')])[1]")
    search_field=(By.CSS_SELECTOR,"input[placeholder='Search by Name']")

    #action methods of rides page objects

    def ridespage(self):
       ride_tab= WebDriverWait(self.driver,70).until(EC.element_to_be_clickable(Rides.rides_option))
       ride_tab.click()
       time.sleep(6)

       #Search field
       search=WebDriverWait(self.driver,90).until(EC.visibility_of_element_located(Rides.search_field))
       search.send_keys("jayansh")
       search.send_keys(Keys.ENTER)   #Click on enter key from keyboard
       time.sleep(4)
       # Scroll to bottom
       self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
       time.sleep(4)
       # Wait or perform some action
       # Scroll back to top
       #self.driver.execute_script("window.scrollTo(0, 0);")



