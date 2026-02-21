# AI-Driven Infrastructure & Code Auditor

A powerful Python automation tool that leverages **Google Gemini 2.5 Flash** to perform deep-scan security audits and code quality reviews across multi-language projects.

##  Key Features
- **Multi-Stack Support:** Automatically detects and analyzes `.py`, `.js`, `.ts`, `.cpp`, `.go`, `.java`, and more.
- **Smart Filtering:** Built-in intelligence to ignore heavy directories (`node_modules`) and sensitive files (`.env`) to ensure data privacy.
- **AI-Powered Insights:** Uses the latest `google-genai` SDK to identify security flaws, logic errors, and "hardcoded secrets".
- **Automated Reporting:** Generates a comprehensive audit report in professional Markdown format.

##  Tech Stack
- **Language:** Python 3
- **AI Engine:** Google Gemini (Gemini 2.5 Flash)
- **SDK:** `google-genai` (Latest 2026 stable release)
- **Libraries:** `os` (System File Handling), `dotenv` (get data from .env)

##  Quick Start

1. **Install Dependencies:**
 ```bash pip install -U google-genai```

2. **Set your API Key:**
 - Create .env file and put GOOGLE_API_KEY=api_key

3. **Run the program**
 ```bash python aiAuditor.py```

### PL

# AI-Driven Infrastructure & Code Auditor 

Potężne narzędzie automatyzujące w Pythonie, wykorzystujące **Google Gemini 2.0/1.5** do przeprowadzania głębokich audytów bezpieczeństwa i jakości kodu w projektach wielojęzycznych.

##  Kluczowe Funkcje
- **Obsługa wielu technologii:** Automatycznie wykrywa i analizuje pliki `.py`, `.js`, `.ts`, `.cpp`, `.go`, `.java` i wiele innych.
- **Inteligentne filtrowanie:** Wbudowana logika ignorowania ciężkich katalogów (`node_modules`) oraz plików wrażliwych (`.env`), aby zapewnić prywatność danych.
- **Analiza oparta na AI:** Wykorzystuje najnowsze SDK `google-genai` do identyfikacji luk bezpieczeństwa, błędów logicznych i "wycieków sekretów".
- **Automatyczne raportowanie:** Generuje kompleksowe raporty z audytu w profesjonalnym formacie Markdown.

##  Stack Technologiczny
- **Język:** Python 
- **Silnik AI:** Google Gemini (Gemini 2.5 Flash)
- **SDK:** `google-genai` (Najnowsza stabilna wersja 2026)
- **Biblioteki:** `os` (Zarządzanie systemem plików), `dotenv` (Do wyciągania danych z env)
