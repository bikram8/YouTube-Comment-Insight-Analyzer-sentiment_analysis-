# ==============================
# IMPORTS
# ==============================

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from webdriver_manager.chrome import ChromeDriverManager

import pandas as pd
import numpy as np
import csv
import io
import time


# ==============================
# FUNCTION TO SCRAPE YOUTUBE COMMENTS
# ==============================

def scrapfyt(url):

    # ==============================
    # CHROME BROWSER CONFIGURATION
    # ==============================

    options = webdriver.ChromeOptions()

    # Run browser in background
    options.add_argument("--headless")

    # Improve browser stability
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    # Disable unnecessary browser features
    options.add_argument("--mute-audio")
    options.add_argument("--disable-extensions")

    # ==============================
    # START CHROME DRIVER
    # ==============================

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    # Set optimized browser size
    driver.set_window_size(960, 800)

    # ==============================
    # OPEN YOUTUBE VIDEO
    # ==============================

    driver.get(url)

    time.sleep(3)

    # ==============================
    # PAUSE VIDEO
    # ==============================

    try:

        pause_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.CLASS_NAME, "ytp-play-button")
            )
        )

        pause_button.click()

    except:
        pass

    # ==============================
    # INITIAL SCROLL TO COMMENTS
    # ==============================

    driver.execute_script("window.scrollBy(0, 600);")

    time.sleep(2)

    # ==============================
    # LOAD ONLY LATEST ~500 COMMENTS
    # ==============================

    # Each scroll loads more comments
    # 8-10 scrolls usually gives around 500 comments

    for i in range(8):

        driver.execute_script(
            "window.scrollTo(0, document.documentElement.scrollHeight);"
        )

        time.sleep(1.5)

    # ==============================
    # SCRAPE VIDEO DETAILS
    # ==============================

    # Video title
    video_title = driver.find_element(
        By.NAME,
        "title"
    ).get_attribute("content")

    # Video owner/channel name
    video_owner = driver.find_elements(
        By.XPATH,
        '//*[@id="text"]/a'
    )[0].text

    # Total comments count shown on YouTube
    video_comment_with_replies = (
        driver.find_element(
            By.XPATH,
            '//*[@id="count"]/yt-formatted-string/span[1]'
        ).text + " Comments"
    )

    # ==============================
    # SCRAPE USERS AND COMMENTS
    # ==============================

    users = driver.find_elements(
        By.XPATH,
        '//*[@id="author-text"]/span'
    )

    comments = driver.find_elements(
        By.XPATH,
        '//*[@id="content-text"]'
    )

    # ==============================
    # SAVE COMMENTS TO CSV
    # ==============================

    with io.open(
        "comments.csv",
        "w",
        newline="",
        encoding="utf-16"
    ) as file:

        writer = csv.writer(
            file,
            delimiter=",",
            quoting=csv.QUOTE_ALL
        )

        # CSV header
        writer.writerow(["Username", "Comment"])

        # Save comment data
        for username, comment in zip(users, comments):

            writer.writerow([
                username.text,
                comment.text
            ])

    # ==============================
    # READ CSV USING PANDAS
    # ==============================

    comments_file = pd.read_csv(
        "comments.csv",
        encoding="utf-16"
    )

    # Replace empty values
    comments_file = comments_file.replace(
        np.nan,
        "-",
        regex=True
    )

    # Save final cleaned comments
    comments_file.to_csv(
        "Full Comments.csv",
        index=False
    )

    # Total scraped comments
    video_comment_without_replies = (
        str(len(comments_file.axes[0])) + " Comments"
    )

    # ==============================
    # CLOSE BROWSER
    # ==============================

    driver.quit()

    # ==============================
    # RETURN DATA
    # ==============================

    return (
        comments_file,
        video_title,
        video_owner,
        video_comment_with_replies,
        video_comment_without_replies
    )