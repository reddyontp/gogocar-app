import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Homescreen:
    def __init__(self,driver,logger):
        self.driver=driver
        self.logger=logger

    #object locators
    dropdownbutton=(By.CSS_SELECTOR,"nav[class='menu-items'] button[class='language-button']")
    dropdown_options = (By.CSS_SELECTOR, "div.language-dropdown button.language-option")


    #Action method

    def click_on_Dropdown(self, language_text="英語" ):
       dropdown= WebDriverWait(self.driver,40).until(EC.element_to_be_clickable(Homescreen.dropdownbutton))
       dropdown.click()
       time.sleep(4)

       options=WebDriverWait(self.driver,40).until(EC.visibility_of_all_elements_located(Homescreen.dropdown_options))

       for option in options:
           if option.text.strip() == language_text:
               #.strip() — removes any extra spaces at the start or end of the text.
            #language_text — the target language you want to select (e.g., "英語").

               option.click()
               time.sleep(4)
               break
       else:
           raise Exception(f"Language option {language_text} not found.")






