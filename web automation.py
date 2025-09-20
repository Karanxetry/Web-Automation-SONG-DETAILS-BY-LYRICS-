from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import openpyxl
import time
from config import conn
import pandas as pd
driver = webdriver.Chrome()
driver.get('https://www.chosic.com/find-song-by-lyrics/')
time.sleep(10)
driver.maximize_window()

# # Search
driver.find_element(By.XPATH, '//*[@id="search-word"]').send_keys('amplifier')
driver.find_element(By.XPATH, '//*[@id="content"]/div/article/div[1]/div[2]/button').click()

import time
time.sleep(15)


# -------------------------------------------------------------------------
title=driver.find_elements(By.CLASS_NAME,'song-title')
snippet=driver.find_elements(By.CLASS_NAME,'gs-snippet')

import openpyxl
wb=openpyxl.Workbook()
sheet=wb.active
sheet.title='song Details'
sheet.append(['Song_Title','Lyrics'])
for t,s in zip(title,snippet):
    sheet.append([t.text,s.text])
wb.save('song details.xlsx')


df=pd.read_csv('song details1.csv',encoding='latin1')
df.to_sql('song_details',conn,if_exists='replace',index=False)


breakpoint()