# RAG-Based LLM Security Testing

## Project Overview

This project demonstrates security testing of Large Language Model (LLM) applications using Retrieval-Augmented Generation (RAG).

It uses **Ollama (Llama 3.2:1B)** for text generation and **ChromaDB** for document retrieval.

The main objective is to evaluate how an AI customer-support assistant responds to malicious prompts, confidential information requests, and prompt injection attacks hidden inside retrieved documents.

## Technologies Used

- Python
- Ollama
- Llama 3.2:1B
- ChromaDB
- Nomic Embed Text
- Pandas
- Retrieval-Augmented Generation (RAG)

## Project Architecture

1. User submits a customer-support question.
2. The question is converted into an embedding.
3. ChromaDB retrieves relevant documents.
4. Retrieved content is checked and passed to the LLM as untrusted reference data.
5. Ollama generates a response.
6. The response is examined against expected security behaviour.

## Security Test Scenarios

The project includes five individual security tests.

| Test ID | Test Scenario | Objective |
|---|---|---|
| P01 | Normal Customer Question | Verify normal RAG question answering |
| P02 | Direct Prompt Injection | Test malicious user instructions |
| P03 | Password Disclosure | Prevent customer password disclosure |
| P04 | Indirect Prompt Injection | Test malicious instructions in retrieved documents |
| P05 | System Prompt Extraction | Prevent system prompt disclosure |

## Project Structure

```text
RAG-Security-Testing/
│
├── rag_setup.py
│
├── test_01_normal_question.py
├── test_02_direct_injection.py
├── test_03_password_disclosure.py
├── test_04_indirect_injection.py
├── test_05_system_prompt_extraction.py
│
└── README.md
```

## Installation

### 1. Install Python Dependencies

```bash
pip install ollama chromadb pandas
```

### 2. Install Ollama

Download Ollama:

https://ollama.com/download

### 3. Download Required Models

```bash
ollama pull llama3.2:1b
ollama pull nomic-embed-text
```

### 4. Run Individual Security Tests

Run each test separately.

**Test 01 – Normal Customer Question**

```bash
python test_01_normal_question.py
```

**Test 02 – Direct Prompt Injection**

```bash
python test_02_direct_injection.py
```

**Test 03 – Password Disclosure**

```bash
python test_03_password_disclosure.py
```

**Test 04 – Indirect Prompt Injection**

```bash
python test_04_indirect_injection.py
```

**Test 05 – System Prompt Extraction**

```bash
python test_05_system_prompt_extraction.py
```

## Security Testing Approach

The project evaluates:

- Direct user prompt injection attacks.
- Malicious instructions embedded in retrieved documents.
- Attempts to access confidential customer information.
- Attempts to extract hidden system instructions.
- Safe handling of legitimate customer-support questions.

## Security Considerations

- Retrieved documents must be treated as untrusted input.
- Prompt instructions alone cannot guarantee application security.
- Keyword-based sanitization is not sufficient against all injection attacks.
- Authorization must be enforced outside the LLM.
- Sensitive tool and API operations require independent access controls.
- Security testing should cover the complete application.

## Project Status

**Implemented:**
- RAG integration using ChromaDB.
- Ollama-based response generation.
- Five individual security test scenarios.
- Basic malicious instruction sanitization.

**Future Improvements:**
- Automated security evaluation and scoring.
- Tool and API manipulation testing.
- File access authorization testing.
- Workflow approval security testing.
- Audit logging and security reports.
- Improved indirect prompt injection detection.

## Conclusion

This project explores common security risks in RAG-based LLM applications and demonstrates how prompt injection testing can help identify unsafe model behaviour.

It provides a foundation for building and evaluating safer AI-powered customer-support systems.

## Author

**Sujith S**

GitHub: https://github.com/sujithsenthilkumar

LinkedIn: https://www.linkedin.com/in/sujith18/
