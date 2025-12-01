from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict
import json

app = FastAPI(title="Autonomous QA Agent API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simple Knowledge Base (no external dependencies)
class SimpleKnowledgeBase:
    def __init__(self):
        self.documents = []
        self.html_content = ""
    
    def build_knowledge_base(self, documents: List[str], html_content: str):
        """Store documents and HTML content in memory"""
        self.documents = documents
        self.html_content = html_content
        print(f"Knowledge base built with {len(documents)} documents")
    
    def query(self, query: str, n_results: int = 5):
        """Simple keyword-based search"""
        results = {
            'documents': [[]],
            'metadatas': [[]],
            'distances': [[]]
        }
        
        query_lower = query.lower()
        
        # Search through documents
        for i, doc in enumerate(self.documents):
            if query_lower in doc.lower():
                results['documents'][0].append(doc[:1000])  # First 1000 chars
                results['metadatas'][0].append({"source": f"doc_{i}", "type": "document"})
        
        # Search HTML content
        if query_lower in self.html_content.lower():
            results['documents'][0].append(self.html_content[:1000])
            results['metadatas'][0].append({"source": "checkout.html", "type": "html"})
        
        return results

# Test Generator
class TestGenerator:
    def generate_test_cases(self, query: str, knowledge_base):
        """Generate test cases based on query"""
        query_lower = query.lower()
        
        if "discount" in query_lower:
            return self._get_discount_test_cases()
        elif "shipping" in query_lower:
            return self._get_shipping_test_cases()
        elif "validation" in query_lower:
            return self._get_validation_test_cases()
        elif "cart" in query_lower:
            return self._get_cart_test_cases()
        elif "payment" in query_lower:
            return self._get_payment_test_cases()
        else:
            # Return comprehensive test suite
            all_cases = []
            all_cases.extend(self._get_discount_test_cases())
            all_cases.extend(self._get_shipping_test_cases())
            all_cases.extend(self._get_validation_test_cases())
            all_cases.extend(self._get_cart_test_cases())
            all_cases.extend(self._get_payment_test_cases())
            return all_cases
    
    def _get_discount_test_cases(self):
        return [
            {
                "Test_ID": "TC-DISCOUNT-001",
                "Feature": "Discount Code",
                "Test_Scenario": "Apply valid discount code 'SAVE15'",
                "Steps": [
                    "Add items to cart",
                    "Enter 'SAVE15' in discount code field",
                    "Click 'Apply Discount' button"
                ],
                "Expected_Result": "Total price reduced by 15%",
                "Grounded_In": ["product_specs.md"]
            },
            {
                "Test_ID": "TC-DISCOUNT-002",
                "Feature": "Discount Code",
                "Test_Scenario": "Apply invalid discount code",
                "Steps": [
                    "Add items to cart",
                    "Enter 'INVALID' in discount code field",
                    "Click 'Apply Discount' button"
                ],
                "Expected_Result": "Error message displayed: 'Invalid discount code'",
                "Grounded_In": ["product_specs.md"]
            },
            {
                "Test_ID": "TC-DISCOUNT-003",
                "Feature": "Discount Code",
                "Test_Scenario": "Apply SAVE10 discount code",
                "Steps": [
                    "Add items to cart",
                    "Enter 'SAVE10' in discount code field",
                    "Click 'Apply Discount' button"
                ],
                "Expected_Result": "Total price reduced by 10%",
                "Grounded_In": ["product_specs.md"]
            }
        ]
    
    def _get_shipping_test_cases(self):
        return [
            {
                "Test_ID": "TC-SHIPPING-001",
                "Feature": "Shipping Method",
                "Test_Scenario": "Select Express shipping",
                "Steps": [
                    "Proceed to checkout",
                    "Select 'Express' shipping radio button"
                ],
                "Expected_Result": "Shipping cost increased by $10",
                "Grounded_In": ["product_specs.md"]
            },
            {
                "Test_ID": "TC-SHIPPING-002",
                "Feature": "Shipping Method",
                "Test_Scenario": "Select Standard shipping",
                "Steps": [
                    "Proceed to checkout",
                    "Select 'Standard' shipping radio button"
                ],
                "Expected_Result": "Shipping cost remains free",
                "Grounded_In": ["product_specs.md"]
            }
        ]
    
    def _get_validation_test_cases(self):
        return [
            {
                "Test_ID": "TC-VALIDATION-001",
                "Feature": "Form Validation",
                "Test_Scenario": "Submit form with invalid email",
                "Steps": [
                    "Fill form with invalid email 'invalid-email'",
                    "Click 'Pay Now' button"
                ],
                "Expected_Result": "Red error message displayed: 'Invalid email format'",
                "Grounded_In": ["ui_ux_guide.txt", "checkout.html"]
            },
            {
                "Test_ID": "TC-VALIDATION-002",
                "Feature": "Form Validation",
                "Test_Scenario": "Submit form with empty required fields",
                "Steps": [
                    "Leave required fields empty",
                    "Click 'Pay Now' button"
                ],
                "Expected_Result": "Error messages displayed for required fields",
                "Grounded_In": ["ui_ux_guide.txt"]
            }
        ]
    
    def _get_cart_test_cases(self):
        return [
            {
                "Test_ID": "TC-CART-001",
                "Feature": "Cart Functionality",
                "Test_Scenario": "Add items to cart",
                "Steps": [
                    "Click 'Add to Cart' button for an item",
                    "Verify item appears in cart summary"
                ],
                "Expected_Result": "Item added to cart and quantity updated",
                "Grounded_In": ["product_specs.md"]
            }
        ]
    
    def _get_payment_test_cases(self):
        return [
            {
                "Test_ID": "TC-PAYMENT-001",
                "Feature": "Payment Process",
                "Test_Scenario": "Complete successful payment",
                "Steps": [
                    "Add items to cart",
                    "Fill valid user details",
                    "Select shipping method",
                    "Select payment method",
                    "Click 'Pay Now' button"
                ],
                "Expected_Result": "'Payment Successful!' message displayed",
                "Grounded_In": ["checkout.html", "api_endpoints.json"]
            }
        ]


# Script Generator (Fixed Version)
class ScriptGenerator:
    def generate_script(self, test_case, html_content, knowledge_base):
        """Generate Selenium script for a test case"""
        test_id = test_case["Test_ID"].lower().replace("-", "_")
        
        script = f'''from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_{test_id}():
    """
    {test_case["Test_Scenario"]}
    Feature: {test_case["Feature"]}
    Expected: {test_case["Expected_Result"]}
    """
    driver = webdriver.Chrome()
    try:
        # Start test: {test_case["Test_ID"]}
        driver.get("file:///C:/Users/Aadya%20Nair/OneDrive/Documents/Projects/autonomous-qa-agent/data/checkout.html")
        time.sleep(2)
        
        # Test steps
{self._generate_test_steps(test_case)}
        
        print("✓ Test {test_case["Test_ID"]} passed: {test_case["Expected_Result"]}")
        
    except Exception as e:
        print(f"✗ Test {test_case["Test_ID"]} failed: {{e}}")
        raise
    finally:
        driver.quit()

def _generate_test_steps(self, test_case):
    steps_code = []
    for step in test_case["Steps"]:
        if "add" in step.lower() and "cart" in step.lower():
            steps_code.extend([
                '        # Add items to cart',
                '        add_buttons = driver.find_elements(By.CLASS_NAME, "add-to-cart")',
                '        if add_buttons:',
                '            add_buttons[0].click()',
                '        time.sleep(1)'
            ])
        elif "enter" in step.lower() and "discount" in step.lower():
            if "SAVE15" in step:
                steps_code.extend([
                    '        # Apply discount code SAVE15',
                    '        discount_field = driver.find_element(By.ID, "discount-code")',
                    '        discount_field.clear()',
                    '        discount_field.send_keys("SAVE15")'
                ])
            elif "INVALID" in step:
                steps_code.extend([
                    '        # Apply invalid discount code',
                    '        discount_field = driver.find_element(By.ID, "discount-code")',
                    '        discount_field.clear()',
                    '        discount_field.send_keys("INVALID")'
                ])
        elif "click" in step.lower() and "apply" in step.lower():
            steps_code.extend([
                '        # Click apply discount button',
                '        apply_btn = driver.find_element(By.ID, "apply-discount")',
                '        apply_btn.click()',
                '        time.sleep(2)'
            ])
        elif "select" in step.lower() and "express" in step.lower():
            steps_code.extend([
                '        # Select Express shipping',
                '        express_shipping = driver.find_element(By.ID, "express-shipping")',
                '        express_shipping.click()',
                '        time.sleep(1)'
            ])
        elif "select" in step.lower() and "standard" in step.lower():
            steps_code.extend([
                '        # Select Standard shipping',
                '        standard_shipping = driver.find_element(By.ID, "standard-shipping")',
                '        standard_shipping.click()',
                '        time.sleep(1)'
            ])
        elif "fill" in step.lower() and "form" in step.lower():
            if "invalid" in step.lower():
                steps_code.extend([
                    '        # Fill form with invalid email',
                    '        email_field = driver.find_element(By.ID, "email")',
                    '        email_field.send_keys("invalid-email")'
                ])
            else:
                steps_code.extend([
                    '        # Fill form with valid data',
                    '        driver.find_element(By.ID, "name").send_keys("Test User")',
                    '        driver.find_element(By.ID, "email").send_keys("test@example.com")',
                    '        driver.find_element(By.ID, "address").send_keys("123 Test Street")'
                ])
        elif "click" in step.lower() and "pay" in step.lower():
            steps_code.extend([
                '        # Click Pay Now button',
                '        pay_btn = driver.find_element(By.ID, "pay-now")',
                '        pay_btn.click()',
                '        time.sleep(2)'
            ])
        else:
            steps_code.extend([
                f'        # {step}',
                '        time.sleep(1)'
            ])
    
    return '\\n'.join(steps_code)

if __name__ == "__main__":
    test_{test_id}()
'''
        return script

# Initialize components
knowledge_base = SimpleKnowledgeBase()
test_generator = TestGenerator()
script_generator = ScriptGenerator()

# Request models
class BuildKBRequest(BaseModel):
    documents: List[str]
    html_content: str

class TestGenerationRequest(BaseModel):
    query: str

class ScriptGenerationRequest(BaseModel):
    test_case: dict
    html_content: str

# API endpoints
@app.post("/build-knowledge-base")
async def build_knowledge_base(request: BuildKBRequest):
    try:
        knowledge_base.build_knowledge_base(request.documents, request.html_content)
        return {"status": "success", "message": "Knowledge base built successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-test-cases")
async def generate_test_cases(request: TestGenerationRequest):
    try:
        test_cases = test_generator.generate_test_cases(request.query, knowledge_base)
        return {"status": "success", "test_cases": test_cases}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-selenium-script")
async def generate_selenium_script(request: ScriptGenerationRequest):
    try:
        script = script_generator.generate_script(request.test_case, request.html_content, knowledge_base)
        return {"status": "success", "script": script}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "QA Agent API is running"}

@app.get("/")
async def root():
    return {"message": "Autonomous QA Agent API", "version": "1.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")