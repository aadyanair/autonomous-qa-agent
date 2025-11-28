import re

class ScriptGenerator:
    def __init__(self):
        self.script_template = """from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_{test_id}():
    \"\"\"
    {test_scenario}
    \"\"\"
    driver = webdriver.Chrome()
    try:
        {test_steps}
        
        print("Test {test_id} passed successfully!")
        
    except Exception as e:
        print(f"Test {test_id} failed: {{e}}")
        raise
    finally:
        driver.quit()

if __name__ == "__main__":
    test_{test_id}()
"""
    
    def generate_script(self, test_case, html_content, knowledge_base):
        """Generate Selenium script for a test case"""
        test_id = test_case["Test_ID"].lower().replace("-", "_")
        test_scenario = test_case["Test_Scenario"]
        
        # Generate test steps based on the test case
        test_steps = self._generate_test_steps(test_case, html_content)
        
        # Format the script
        script = self.script_template.format(
            test_id=test_id,
            test_scenario=test_scenario,
            test_steps=test_steps
        )
        
        return script
    
    def _generate_test_steps(self, test_case, html_content):
        """Generate Selenium test steps based on test case and HTML structure"""
        steps = []
        
        for step_description in test_case["Steps"]:
            selenium_code = self._step_to_selenium(step_description, html_content)
            if selenium_code:
                steps.append(selenium_code)
        
        return "\n        ".join(steps)
    
    def _step_to_selenium(self, step_description, html_content):
        """Convert natural language step to Selenium code"""
        step_lower = step_description.lower()
        
        if "add items to cart" in step_lower:
            return self._generate_cart_addition_code(html_content)
        elif "enter" in step_lower and "discount" in step_lower:
            return self._generate_discount_application_code(step_description, html_content)
        elif "click" in step_lower and "apply" in step_lower:
            return 'driver.find_element(By.ID, "apply-discount").click()'
        elif "select" in step_lower and "shipping" in step_lower:
            return self._generate_shipping_selection_code(step_description, html_content)
        elif "fill form" in step_lower:
            return self._generate_form_filling_code(html_content)
        elif "click" in step_lower and "pay" in step_lower:
            return 'driver.find_element(By.ID, "pay-now").click()'
        else:
            return f'# {step_description}\n        print("Executing: {step_description}")'
    
    def _generate_cart_addition_code(self, html_content):
        """Generate code to add items to cart"""
        if "add-to-cart" in html_content:
            return 'driver.find_element(By.CLASS_NAME, "add-to-cart").click()\n        time.sleep(1)'
        else:
            return '# Adding items to cart\n        print("Adding items to cart")'
    
    def _generate_discount_application_code(self, step_description, html_content):
        """Generate code to apply discount"""
        code_match = re.search(r"['\"]([^'\"]+)['\"]", step_description)
        discount_code = code_match.group(1) if code_match else "SAVE15"
        
        if "discount-code" in html_content:
            return f'driver.find_element(By.ID, "discount-code").send_keys("{discount_code}")'
        else:
            return f'# Enter discount code: {discount_code}'
    
    def _generate_shipping_selection_code(self, step_description, html_content):
        """Generate code to select shipping method"""
        if "express" in step_description.lower():
            return 'driver.find_element(By.ID, "express-shipping").click()'
        else:
            return 'driver.find_element(By.ID, "standard-shipping").click()'
    
    def _generate_form_filling_code(self, html_content):
        """Generate code to fill the form"""
        form_code = []
        if "email" in html_content:
            form_code.append('driver.find_element(By.ID, "email").send_keys("test@example.com")')
        if "name" in html_content:
            form_code.append('driver.find_element(By.ID, "name").send_keys("Test User")')
        if "address" in html_content:
            form_code.append('driver.find_element(By.ID, "address").send_keys("123 Test St")')
        
        return "\n        ".join(form_code) if form_code else '# Fill form fields'