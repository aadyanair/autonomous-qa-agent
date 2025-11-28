import json
import re

class TestGenerator:
    def __init__(self):
        self.test_case_template = {
            "Test_ID": "",
            "Feature": "",
            "Test_Scenario": "",
            "Steps": [],
            "Expected_Result": "",
            "Grounded_In": []
        }
    
    def generate_test_cases(self, query: str, knowledge_base):
        """Generate test cases based on query and knowledge base"""
        # Query knowledge base for relevant information
        relevant_docs = knowledge_base.query(query)
        
        # Build context from retrieved documents
        context = self._build_context(relevant_docs)
        
        # Generate test cases using the context (simulated LLM response)
        test_cases = self._simulate_llm_test_generation(query, context)
        
        return test_cases
    
    def _build_context(self, relevant_docs):
        """Build context from relevant documents"""
        context = ""
        for doc, metadata in zip(relevant_docs['documents'][0], relevant_docs['metadatas'][0]):
            source = metadata.get('source', 'unknown')
            context += f"Source: {source}\nContent: {doc}\n\n"
        return context
    
    def _simulate_llm_test_generation(self, query, context):
        """Simulate LLM test case generation based on context"""
        # In a real implementation, this would call an actual LLM
        # For this example, we'll return predefined test cases based on the query
        
        if "discount" in query.lower():
            return self._generate_discount_test_cases(context)
        elif "shipping" in query.lower():
            return self._generate_shipping_test_cases(context)
        elif "validation" in query.lower():
            return self._generate_validation_test_cases(context)
        else:
            return self._generate_comprehensive_test_cases(context)
    
    def _generate_discount_test_cases(self, context):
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
            }
        ]
    
    def _generate_shipping_test_cases(self, context):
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
    
    def _generate_validation_test_cases(self, context):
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
            }
        ]
    
    def _generate_comprehensive_test_cases(self, context):
        # Return a combination of all test types
        all_cases = []
        all_cases.extend(self._generate_discount_test_cases(context))
        all_cases.extend(self._generate_shipping_test_cases(context))
        all_cases.extend(self._generate_validation_test_cases(context))
        return all_cases