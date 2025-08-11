import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys


class Dispatch:
    def __init__(self,driver,logger):
        self.driver=driver
        self.logger=logger

    #Locators
    dispatch_option=(By.XPATH,"(//span[contains(text(),'Dispatching')])[1]")
    phone_number=(By.CSS_SELECTOR,"input[placeholder='Phone Number']")
    last_name=(By.CSS_SELECTOR,"#lastName")
    first_name=(By.CSS_SELECTOR,"#firstName")
    drop_down=(By.XPATH,"(//div[@class='custom-dropdown'])[1]")
    title=(By.XPATH,"(//li[normalize-space()='Ms'])[1]")
    pickup_locaton=(By.XPATH,"(//div[@class='custom-dropdown2'])[1]")
    Favourites=(By.CSS_SELECTOR,"body app-root li:nth-child(1)")
    landmarkdropdown=(By.XPATH,"(//div[@class='custom-dropdown2'])[2]")
    landmarklocation=(By.CSS_SELECTOR,"body app-root li:nth-child(2)")
    dropoffdropdown=(By.XPATH,"(//div[@class='custom-dropdown2'])[2]")
    dropofffavritelocation=(By.CSS_SELECTOR,"body app-root li:nth-child(2)")
    dropofflandmarkdropdown=(By.XPATH,"(//div)[55]")
    dropofflandmarkselect=(By.CSS_SELECTOR,"body app-root li:nth-child(1)")
    broadcastbutton=(By.CSS_SELECTOR,"button[class='broadcast']")




    #Action methods
    def click_on_dispatch(self):
        dispacth=WebDriverWait(self.driver,40).until(EC.element_to_be_clickable(Dispatch.dispatch_option))
        dispacth.click()
        time.sleep(4)
        WebDriverWait(self.driver,30).until(EC.visibility_of_element_located(Dispatch.phone_number)).send_keys("9949334941")
        time.sleep(1)
        WebDriverWait(self.driver,30).until(EC.visibility_of_element_located(Dispatch.last_name)).send_keys("byreddy")
        time.sleep(1)
        WebDriverWait(self.driver,30).until(EC.visibility_of_element_located(Dispatch.first_name)).send_keys(("madhu"))
        time.sleep(1)
        dpdwn=WebDriverWait(self.driver,30).until(EC.element_to_be_clickable(Dispatch.drop_down))
        dpdwn.click()
        time.sleep(3)
        title_name=WebDriverWait(self.driver,30).until(EC.element_to_be_clickable(Dispatch.title))
        title_name.click()
        time.sleep(3)
        pickup= WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(Dispatch.pickup_locaton))
        pickup.click()
        time.sleep(3)
        Favspot=WebDriverWait(self.driver,30).until(EC.element_to_be_clickable(Dispatch.Favourites))
        Favspot.click()
        time.sleep(3)
        lmarkdpdwn=WebDriverWait(self.driver,30).until(EC.element_to_be_clickable(Dispatch.landmarkdropdown))
        lmarkdpdwn.click()
        time.sleep(3)
        lmarklocation=WebDriverWait(self.driver,30).until(EC.element_to_be_clickable(Dispatch.landmarklocation))
        lmarklocation.click()
        time.sleep(3)

        # Close dropdown using ESC key
       # self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
       # time.sleep(3)

        dropoff_element = WebDriverWait(self.driver, 40).until(EC.presence_of_element_located(Dispatch.dropoffdropdown))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dropoff_element)
        time.sleep(3)
        dropoff_element.click()

        dropdwn=WebDriverWait(self.driver,40).until(EC.element_to_be_clickable(Dispatch.dropoffdropdown))
        dropdwn.click()
        time.sleep(3)
        dropofffvlocation=WebDriverWait(self.driver,40).until(EC.element_to_be_clickable(Dispatch.dropofffavritelocation))
        dropofffvlocation.click()
        time.sleep(3)
        dpoflandmark=WebDriverWait(self.driver,40).until(EC.element_to_be_clickable(Dispatch.dropofflandmarkdropdown))
        dpoflandmark.click()
        time.sleep(3)
        droplandmarklocation=WebDriverWait(self.driver,40).until(EC.element_to_be_clickable(Dispatch.dropofflandmarkselect))
        droplandmarklocation.click()
        time.sleep(3)

        broadcast=WebDriverWait(self.driver,40).until(EC.element_to_be_clickable(Dispatch.broadcastbutton))
        broadcast.click()
        time.sleep(7)

















        


