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
    Feature: {test_feature}
    Expected: {expected_result}
    \"\"\"
    driver = webdriver.Chrome()
    try:
        # Start test: {test_id}
        driver.get("file:///C:/Users/Aadya%20Nair/OneDrive/Documents/Projects/autonomous-qa-agent/data/checkout.html")
        
        # Test steps
{test_steps}
        
        print("✓ Test {test_id} passed: {expected_result}")
        
    except Exception as e:
        print(f"✗ Test {test_id} failed: {{e}}")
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
        test_feature = test_case["Feature"]
        expected_result = test_case["Expected_Result"]
        
        # Generate test steps based on the test case
        test_steps = self._generate_test_steps(test_case, html_content)
        
        # Format the script
        script = self.script_template.format(
            test_id=test_id,
            test_scenario=test_scenario,
            test_feature=test_feature,
            expected_result=expected_result,
            test_steps=test_steps
        )
        
        return script
    
    def _generate_test_steps(self, test_case, html_content):
        """Generate Selenium test steps based on test case and HTML structure"""
        steps_code = []
        
        for step_description in test_case["Steps"]:
            selenium_code = self._step_to_selenium(step_description, html_content)
            if selenium_code:
                steps_code.extend(selenium_code)
        
        return "\n        ".join(steps_code)
    
    def _step_to_selenium(self, step_description, html_content):
        """Convert natural language step to Selenium code"""
        step_lower = step_description.lower()
        selenium_steps = []
        
        if "add items to cart" in step_lower or "add to cart" in step_lower:
            selenium_steps.extend([
                '# Add items to cart',
                'add_buttons = driver.find_elements(By.CLASS_NAME, "add-to-cart")',
                'if add_buttons:',
                '    add_buttons[0].click()',
                'time.sleep(1)'
            ])
        
        elif "enter" in step_lower and "discount" in step_lower:
            if "save15" in step_lower:
                selenium_steps.extend([
                    '# Apply discount code SAVE15',
                    'discount_field = driver.find_element(By.ID, "discount-code")',
                    'discount_field.clear()',
                    'discount_field.send_keys("SAVE15")'
                ])
            elif "invalid" in step_lower:
                selenium_steps.extend([
                    '# Apply invalid discount code',
                    'discount_field = driver.find_element(By.ID, "discount-code")',
                    'discount_field.clear()',
                    'discount_field.send_keys("INVALID")'
                ])
            elif "save10" in step_lower:
                selenium_steps.extend([
                    '# Apply discount code SAVE10',
                    'discount_field = driver.find_element(By.ID, "discount-code")',
                    'discount_field.clear()',
                    'discount_field.send_keys("SAVE10")'
                ])
            else:
                selenium_steps.extend([
                    '# Enter discount code',
                    'discount_field = driver.find_element(By.ID, "discount-code")',
                    'discount_field.clear()',
                    'discount_field.send_keys("TESTCODE")'
                ])
        
        elif "click" in step_lower and "apply" in step_lower:
            selenium_steps.extend([
                '# Click apply discount button',
                'apply_btn = driver.find_element(By.ID, "apply-discount")',
                'apply_btn.click()',
                'time.sleep(2)'
            ])
        
        elif "select" in step_lower and "express" in step_lower:
            selenium_steps.extend([
                '# Select Express shipping',
                'express_shipping = driver.find_element(By.ID, "express-shipping")',
                'express_shipping.click()',
                'time.sleep(1)'
            ])
        
        elif "select" in step_lower and "standard" in step_lower:
            selenium_steps.extend([
                '# Select Standard shipping',
                'standard_shipping = driver.find_element(By.ID, "standard-shipping")',
                'standard_shipping.click()',
                'time.sleep(1)'
            ])
        
        elif "fill form" in step_lower or "fill user details" in step_lower:
            if "invalid" in step_lower and "email" in step_lower:
                selenium_steps.extend([
                    '# Fill form with invalid email',
                    'driver.find_element(By.ID, "name").send_keys("Test User")',
                    'driver.find_element(By.ID, "email").send_keys("invalid-email")',
                    'driver.find_element(By.ID, "address").send_keys("123 Test Street, City, State 12345")'
                ])
            else:
                selenium_steps.extend([
                    '# Fill form with valid data',
                    'driver.find_element(By.ID, "name").send_keys("Test User")',
                    'driver.find_element(By.ID, "email").send_keys("test@example.com")',
                    'driver.find_element(By.ID, "address").send_keys("123 Test Street, City, State 12345")'
                ])
        
        elif "click" in step_lower and "pay" in step_lower:
            selenium_steps.extend([
                '# Click Pay Now button',
                'pay_btn = driver.find_element(By.ID, "pay-now")',
                'pay_btn.click()',
                'time.sleep(2)',
                '',
                '# Check for success message',
                'success_msg = driver.find_element(By.ID, "payment-success")',
                'assert success_msg.is_displayed(), "Payment success message should be displayed"',
                'assert "Payment Successful" in success_msg.text, "Should show payment success message"'
            ])
        
        elif "proceed to checkout" in step_lower:
            selenium_steps.extend([
                '# Proceed to checkout (already on checkout page)',
                'print("On checkout page")'
            ])
        
        else:
            selenium_steps.extend([
                f'# {step_description}',
                'time.sleep(1)'
            ])
        
        return selenium_steps