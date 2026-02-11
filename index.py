
from itertools import zip_longest
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
Get_link = []
def Data_Comparison(data:list[list[str]]):
    datain:list[bool] = []
    for one,two in zip_longest(data[0],data[1],fillvalue=0):
        if one == two:
            datain.append(True)
        else:
            datain.append(False)
    return all(datain)
def driver():
    options = Options()
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    radical_link = "https://www.youtube.com"
    service = Service(executable_path="./geckodriver")
    driver = webdriver.Firefox(options=options, service=service)
    driver.set_window_size(1920, 1080)
    driver.maximize_window()
    driver.get(radical_link)
    driver.implicitly_wait(500)
    input_for_search = driver.find_element(by=By.CSS_SELECTOR,value='input[name="search_query"]')
    btn_for_search = driver.find_element(by=By.CSS_SELECTOR,value='button[aria-label="Search"]')
    input_for_search.send_keys("alan walker")
    btn_for_search.click()
    driver.implicitly_wait(500)
    container_of_all_video = driver.find_elements(by=By.CSS_SELECTOR,value='div[id="dismissible"]')
    for element in container_of_all_video:
        link_container = element.find_element(by=By.CSS_SELECTOR,value="ytd-thumbnail")
        wait = WebDriverWait(driver=driver,timeout=15)
        wait.until(lambda _ : link_container.is_displayed())
        balise_a = link_container.find_element(by=By.CSS_SELECTOR,value="a")
        print(balise_a.get_attribute("href"))
    driver.quit()

driver()