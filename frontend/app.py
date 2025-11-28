import streamlit as st
import requests
import json
import os

# Backend API URL
BACKEND_URL = "http://localhost:8000"

def main():
    st.set_page_config(
        page_title="Autonomous QA Agent",
        page_icon="🤖",
        layout="wide"
    )
    
    st.title("🤖 Autonomous QA Agent")
    st.markdown("Generate test cases and Selenium scripts from your project documentation")
    
    # Initialize session state
    if 'knowledge_base_built' not in st.session_state:
        st.session_state.knowledge_base_built = False
    if 'test_cases' not in st.session_state:
        st.session_state.test_cases = []
    if 'selected_test_case' not in st.session_state:
        st.session_state.selected_test_case = None
    
    # Sidebar for document upload
    with st.sidebar:
        st.header("📁 Knowledge Base Setup")
        
        # Support documents upload
        st.subheader("Support Documents")
        uploaded_docs = st.file_uploader(
            "Upload support documents (MD, TXT, JSON, PDF)",
            type=['md', 'txt', 'json', 'pdf'],
            accept_multiple_files=True
        )
        
        # HTML content input
        st.subheader("Web Page HTML")
        html_file = st.file_uploader("Upload checkout.html", type=['html'])
        html_content = st.text_area("Or paste HTML content", height=200)
        
        if st.button("🏗️ Build Knowledge Base", type="primary"):
            if (uploaded_docs or html_file or html_content):
                build_knowledge_base(uploaded_docs, html_file, html_content)
            else:
                st.error("Please upload documents or provide HTML content")
    
    # Main content area
    tab1, tab2, tab3 = st.tabs(["🧪 Test Generation", "📜 Script Generation", "⚙️ Settings"])
    
    with tab1:
        st.header("Test Case Generation")
        
        if not st.session_state.knowledge_base_built:
            st.warning("Please build the knowledge base first using the sidebar")
        else:
            # Test generation query
            query = st.text_area(
                "Enter your test generation query:",
                value="Generate all positive and negative test cases for the discount code feature",
                height=100
            )
            
            if st.button("🎯 Generate Test Cases", type="primary"):
                with st.spinner("Generating test cases..."):
                    test_cases = generate_test_cases(query)
                    if test_cases:
                        st.session_state.test_cases = test_cases
                        st.success(f"Generated {len(test_cases)} test cases!")
            
            # Display generated test cases
            if st.session_state.test_cases:
                st.subheader("Generated Test Cases")
                for i, test_case in enumerate(st.session_state.test_cases):
                    with st.expander(f"🧩 {test_case['Test_ID']}: {test_case['Test_Scenario']}"):
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write("**Feature:**", test_case['Feature'])
                            st.write("**Scenario:**", test_case['Test_Scenario'])
                            st.write("**Expected Result:**", test_case['Expected_Result'])
                        
                        with col2:
                            st.write("**Steps:**")
                            for step in test_case['Steps']:
                                st.write(f"- {step}")
                            
                            st.write("**Grounded In:**", ", ".join(test_case['Grounded_In']))
                        
                        if st.button(f"Select for Script Generation", key=f"select_{i}"):
                            st.session_state.selected_test_case = test_case
                            st.success(f"Selected {test_case['Test_ID']} for script generation!")
    
    with tab2:
        st.header("Selenium Script Generation")
        
        if not st.session_state.knowledge_base_built:
            st.warning("Please build the knowledge base first")
        elif not st.session_state.selected_test_case:
            st.warning("Please select a test case from the Test Generation tab")
        else:
            st.subheader("Selected Test Case")
            tc = st.session_state.selected_test_case
            st.write(f"**{tc['Test_ID']}**: {tc['Test_Scenario']}")
            
            if st.button("⚡ Generate Selenium Script", type="primary"):
                with st.spinner("Generating Selenium script..."):
                    script = generate_selenium_script(tc)
                    if script:
                        st.subheader("Generated Selenium Script")
                        st.code(script, language='python')
                        
                        # Download button
                        st.download_button(
                            label="📥 Download Script",
                            data=script,
                            file_name=f"{tc['Test_ID']}.py",
                            mime="text/x-python"
                        )

def build_knowledge_base(uploaded_docs, html_file, html_content):
    """Build knowledge base from uploaded documents and HTML"""
    try:
        documents = []
        
        # Process uploaded documents
        if uploaded_docs:
            for doc in uploaded_docs:
                content = doc.getvalue().decode("utf-8")
                documents.append(content)
        
        # Process HTML content
        final_html_content = ""
        if html_file:
            final_html_content = html_file.getvalue().decode("utf-8")
        elif html_content:
            final_html_content = html_content
        
        # Send to backend
        response = requests.post(
            f"{BACKEND_URL}/build-knowledge-base",
            json={
                "documents": documents,
                "html_content": final_html_content
            }
        )
        
        if response.status_code == 200:
            st.session_state.knowledge_base_built = True
            st.success("✅ Knowledge base built successfully!")
        else:
            st.error(f"Failed to build knowledge base: {response.text}")
    
    except Exception as e:
        st.error(f"Error building knowledge base: {str(e)}")

def generate_test_cases(query):
    """Generate test cases based on query"""
    try:
        response = requests.post(
            f"{BACKEND_URL}/generate-test-cases",
            json={"query": query}
        )
        
        if response.status_code == 200:
            data = response.json()
            return data.get('test_cases', [])
        else:
            st.error(f"Failed to generate test cases: {response.text}")
            return []
    
    except Exception as e:
        st.error(f"Error generating test cases: {str(e)}")
        return []

def generate_selenium_script(test_case):
    """Generate Selenium script for selected test case"""
    try:
        # Get HTML content from session state or re-upload
        html_content = st.session_state.get('html_content', '')
        
        response = requests.post(
            f"{BACKEND_URL}/generate-selenium-script",
            json={
                "test_case": test_case,
                "html_content": html_content
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            return data.get('script', '')
        else:
            st.error(f"Failed to generate script: {response.text}")
            return ''
    
    except Exception as e:
        st.error(f"Error generating script: {str(e)}")
        return ''

if __name__ == "__main__":
    main()