from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
import time
url = input("ВВедите ссылку: ")
lnk_text = input("Введите текст ссылки: ")
if not url.startswith(("http://", "https://")):
    url = "https://" + url 
firefox_options = Options()
firefox_options.add_argument("--headless")
driver = webdriver.Firefox(options=firefox_options)
driver.get(url)
time.sleep(50)
links = driver.find_elements(By.PARTIAL_LINK_TEXT, lnk_text)
for link in links:
    href = link.get_attribute("href")
    print(href)
driver.quit()