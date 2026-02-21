import os
from dotenv import load_dotenv
from google.genai import Client

load_dotenv()

def get_project_files(directory):
    valid_extension = ('.py', '.js', '.java', '.cpp', '.c', '.cs', '.rb', '.go', '.ts', '.php', '.html', '.css' ,'.json', '.xml', '.yml', '.yaml', '.tsx', '.jsx')
    
    ignored_dirs = {'node_modules', '.git', '__pycache__', '.env', 'venv'}
    
    files_to_analyze = []
    
    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if d not in ignored_dirs]
        
        for file in files:
            if file.endswith(valid_extension):
                full_path = os.path.join(root, file)
                files_to_analyze.append(full_path)
                
    return files_to_analyze

def read_files_content(file_list):
    all_code = ""
    
    for file_path in file_list:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
                all_code += f"\n// File: {file_path}\n{content}\n"
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
    return all_code


def analyze_code_with_gemini(source_code):
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable not set.")
    
    client = Client(api_key=api_key)
    
    model="gemini-2.5-flash"
    
    prompt = f"""
                ROLE: You are a Senior Full-Stack Developer and Lead Cybersecurity Auditor.
                TASK: Conduct a rigorous security and quality audit of the provided source code.

                ANALYSIS CRITERIA:
                1. SECURITY: Identify hardcoded credentials, API keys, secrets, and vulnerabilities (SQL Injection, XSS, CSRF).
                2. ARCHITECTURE: Evaluate code modularity, redundancy, and adherence to design patterns.
                3. BEST PRACTICES: Check for Clean Code principles, naming conventions, and language-specific standards (e.g., PEP 8 for Python).
                4. OPTIMIZATION: Spot performance bottlenecks and inefficient algorithms.

                OUTPUT: Provide a detailed report in Markdown format with "Severity" levels (Low, Medium, High, Critical) for each finding.

                SOURCE CODE TO AUDIT:
                {source_code}
                """
    
    response = client.models.generate_content(model=model, contents=prompt)
    
    return response.text

if __name__ == "__main__":
    path_to_scan = "."
    files = get_project_files(path_to_scan)
    
    full_project_code = read_files_content(files)
    
    report = analyze_code_with_gemini(full_project_code)
    
    with open("audit_report.md", "w", encoding="utf-8") as report_file:
        report_file.write(report)
    print("Finished, saved in audit_report.md")
    
    