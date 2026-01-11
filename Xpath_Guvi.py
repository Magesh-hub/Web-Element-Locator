from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def main():
    driver = webdriver.Chrome()
    driver.get("https://www.guvi.in/")
    driver.maximize_window()

    try:
        wait = WebDriverWait(driver, 15)

        courses = wait.until(
            EC.visibility_of_element_located((By.XPATH, "//a[contains(normalize-space(.), 'Courses')]"))
        )
        print("Selected Element Text:", courses.text)

        parent = courses.find_element(By.XPATH, "./parent::li")
        print("Parent Tag:", parent.tag_name)

        first_child = parent.find_element(By.XPATH, "child::*")
        print("First Child Tag:", first_child.tag_name)

        try:
            second_sibling = parent.find_element(By.XPATH, "following-sibling::li[2]")
            print("Second Sibling Text:", second_sibling.text)
        except:
            print("Second sibling not found.")


        parent_href = driver.find_element(By.XPATH, "//*[@href='/courses']/parent::li")
        print("Parent of href element Tag:", parent_href.tag_name)


        ancestors = driver.find_elements(By.XPATH, "//a[contains(normalize-space(.), 'Courses')]/ancestor::*")
        print("Total Ancestors Found:", len(ancestors))
        for anc in ancestors:
            print("Ancestor Tag:", anc.tag_name)


        following_siblings = parent.find_elements(By.XPATH, "following-sibling::li")
        print("Following Siblings:")
        for sib in following_siblings:
            print("Sibling Text:", sib.text)


        preceding_siblings = parent.find_elements(By.XPATH, "preceding-sibling::li")
        print("Preceding Siblings:")
        for sib in preceding_siblings:
            print("Sibling Text:", sib.text)

    except Exception as e:
        print("Error occurred:", e)

    finally:
        driver.quit()

if __name__ == "__main__":
    main()
