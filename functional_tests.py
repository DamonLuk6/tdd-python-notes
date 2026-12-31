import unittest
from selenium import webdriver

class NewVisitorTest(unittest.TestCase):
    def setUp(self):
        self.browser = webdriver.Firefox()

    def teardown(self):
        self.browser.quit()

    def test_can_start_a_to_do_list(self):
        #Damon has heard about a cool new online to do app
        #She goes to check out its homepage
        self.browser.get("http://localhost:8000")

        #He notices the page title and header mentions to do lists
        self.assertIn("To-Do", self.browser.title)

        #He is invited to enter a to do item right away 
        self.fail("Finish the test!")

        #He types "Buy peacock feathers" into a textbox

        #When he hits enter, the page updates and now the page lists
        #"1: Buy peacock feathers" as an item in a to do list

        #there is still a text box inviting him to add another item 
        #He enters "Use peacock feathers to make a fly"

        #The page updates again, and now shows both items on his list

        #satisfied, he goes back to sleep


if __name__ == "__main__":
    unittest.main()