from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
import time 
import random 


driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://tutorialsninja.com/demo/")
time.sleep(2)

phone = driver.find_element(By.XPATH,"//a[normalize-space()='Phones & PDAs']")
phone.click()
time.sleep(2)

# click iphone
iphone = driver.find_element(By.XPATH,"//img[@title='iPhone']")
iphone.click()
time.sleep(2)

# click iphone image
iphone_image = driver.find_element(By.XPATH,"//li[1]//a[1]//img[1]")
iphone_image.click()
time.sleep(2)

#next click iphone image
next_iphone_image = driver.find_element(By.XPATH,"//button[@title='Next (Right arrow key)']")
for i in range(0,5):
    next_iphone_image.click()
    time.sleep(2)

#save screen shot
driver.save_screenshot("screenshot#"+str(random.randint(1,10))+'.png')

# close image
close_image = driver.find_element(By.XPATH,"//button[@title='Close (Esc)']")
close_image.click()
time.sleep(2)

# type 2 iphone
quantity = driver.find_element(By.ID,"input-quantity")
quantity.click()
time.sleep(2)

#clear quantity
quantity.clear()
quantity.send_keys("2")
time.sleep(2)

# add to cart
addCart = driver.find_element(By.XPATH,"//button[@id='button-cart']")
addCart.click()
time.sleep(2)

#show that product
showIphone = driver.find_element(By.XPATH,"//span[@id='cart-total']")
showIphone.click()
time.sleep(2)

# click laptop
click_laptop = driver.find_element(By.XPATH,"//a[normalize-space()='Laptops & Notebooks']")
actions = ActionChains(driver)
actions.move_to_element(click_laptop).perform()
time.sleep(2)

click_all_laptop = driver.find_element(By.XPATH,"//a[normalize-space()='Show AllLaptops & Notebooks']")
click_all_laptop.click()
time.sleep(2)

# click hp
hp = driver.find_element(By.XPATH,"//img[@title='HP LP3065']")
hp.click()
time.sleep(2)

#scroll
add_to_cart_2 =  driver.find_element(By.XPATH,"//button[@id='button-cart']")
add_to_cart_2.location_once_scrolled_into_view
time.sleep(2)

#calender
calender = driver.find_element(By.XPATH,"//i[@class='fa fa-calendar']")
calender.click()
time.sleep(2)

while True:
    month_year = driver.find_element(By.XPATH,"//th[@class='picker-switch']")
    
    if month_year.text == "December 2026":
        break
    
    next_month_year = driver.find_element(By.XPATH,"//th[@class='next']")
    next_month_year.click()
    time.sleep(1)
    
#day 31
calender_date = driver.find_element(By.XPATH,"//td[normalize-space()='31']")
calender_date.click()
time.sleep(2)

add_to_cart_2.click()
time.sleep(2)