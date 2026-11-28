# GenAI Token & Cost Analyzer

A Python-based tool that integrates with the OpenAI Chat Completions API to generate AI responses, automatically track token consumption, estimate API costs, and monitor usage across multiple requests within a single session.

This project was developed as part of the **Gen-AI Tools for Developers** learning course on Mahara Tech.

---

## Project Overview

Working with Large Language Models (LLMs) through APIs involves more than simply sending prompts and receiving responses. Developers also need to understand how API usage is measured and how much each request costs.

The **GenAI Token & Cost Analyzer** provides a simple command-line interface (CLI) that allows users to interact with an AI model while automatically monitoring token usage and estimating the associated API costs.

The application tracks both input and output tokens, calculates the estimated cost of each request, and maintains cumulative statistics throughout the session.

## Features

- **Chat Completion Integration:** Send prompts to an AI model using the OpenAI Chat Completions API.
- **AI Response Generation:** Receive and display generated responses directly in the terminal.
- **Automated Token Tracking:** Extract input, output, and total token counts from API responses.
- **Cost Estimation:** Calculate input, output, and total estimated API costs based on configurable model pricing.
- **Multi-Request Sessions:** Submit multiple prompts without restarting the application.
- **Session Monitoring:** Accumulate token consumption and estimated costs across all successful requests.
- **Session Summary:** Display a final report containing request counts, token statistics, and total estimated session cost.
- **Error Handling:** Handle API errors, missing API keys, unavailable usage information, and unsupported pricing configurations.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| OpenAI Python SDK | API integration |
| OpenAI Chat Completions API | AI response generation |
| python-dotenv | Environment variable management |
| JSON / Python Dictionaries | Handling structured data and usage statistics |

## Project Structure

```text
genai-token-cost-analyzer/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── api_client.py
│   └── cost_calculator.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### File Descriptions

| File | Description |
|---|---|
| `main.py` | Main application entry point. Controls user interaction, API requests, token tracking, and session reporting. |
| `api_client.py` | Handles authentication and communication with the Chat Completions API. |
| `cost_calculator.py` | Stores configurable model pricing and calculates estimated API costs. |
| `.env` | Stores private configuration values, including the API key. |
| `.env.example` | Provides an example of the required environment variables. |
| `.gitignore` | Prevents sensitive files and unnecessary directories from being uploaded to GitHub. |
| `requirements.txt` | Lists the required Python dependencies. |

## Getting Started

Follow these steps to install and run the project locally.

### 1. Prerequisites

Make sure you have:

- Python 3.10 or later.
- An OpenAI API key.
- An API account with the required access and billing configuration.

**Note:** ChatGPT subscriptions and OpenAI API billing are separate services.

### 2. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/genai-token-cost-analyzer.git
```

Navigate to the project directory:

```bash
cd genai-token-cost-analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Copy the structure from `.env.example`:

```env
OPENAI_API_KEY=your_api_key_here
MODEL_NAME=your_model_name
```

Replace the placeholders with your API key and a supported model name.

**Important:** Never upload your `.env` file or expose your API key in public repositories.

### 6. Configure Model Pricing

Open:

```text
src/cost_calculator.py
```

Configure the pricing dictionary according to the current official pricing of your selected model.

Example:

```python
MODEL_PRICING = {
    "your_model_name": {
        "input": 0.15,
        "output": 0.60
    }
}
```

Prices are expressed in USD per one million tokens.

The example values are illustrative only. Always verify the latest pricing before using the calculator for actual cost estimates.

Official pricing:
https://developers.openai.com/api/docs/pricing

### 7. Run the Application

From the project root directory, execute:

```bash
python -m src.main
```

The application will start in your terminal and prompt you to enter a question.

---

## How to Use

Once the application starts:

1. Enter your prompt in the terminal.
2. The application sends your prompt to the configured AI model.
3. The generated response is displayed.
4. Token consumption is extracted automatically from the API response.
5. Estimated input, output, and total costs are calculated.
6. Session statistics are updated.
7. Enter another prompt to continue the session.
8. Type `exit` to terminate the session and display the final summary.

### Example Application Output

```text
=============================================
       GEN-AI API COST ANALYZER
=============================================

Enter your prompt (or 'exit' to quit):
Explain what is Big Data Analytics!

AI RESPONSE:
---------------------------------------------
Big Data Analytics is the process of analyzing
large datasets to discover useful patterns,
trends, and insights.

TOKEN ANALYSIS
---------------------------------------------
Input Tokens:       12
Output Tokens:      45
Total Tokens:       57

COST ANALYSIS
---------------------------------------------
Model:              your_model_name
Input Cost:         $0.0000018000
Output Cost:        $0.0000270000
Total Estimated:    $0.0000288000

Enter your prompt (or 'exit' to quit):
What is Machine Learning?

...

Enter your prompt (or 'exit' to quit): exit

=============================================
             SESSION SUMMARY
=============================================
Total Requests:       2
Total Input Tokens:   25
Total Output Tokens:  90
Total Tokens:         115
---------------------------------------------
Total Session Cost:   $0.0000576000
=============================================
```

*Note: All values in this example are illustrative and may differ depending on the selected model, prompts, generated responses, and configured pricing.*

---

## How Token Tracking Works

The application retrieves token usage directly from the API response using the `usage` object.

The following properties are used:

| Property | Description |
|---|---|
| `response.usage.prompt_tokens` | Number of input tokens |
| `response.usage.completion_tokens` | Number of output tokens |
| `response.usage.total_tokens` | Total tokens consumed |

The application does not estimate token counts from words or characters. It relies on the usage information returned by the API.

## Cost Calculation

API costs are calculated separately for input and output tokens.

**Input Cost:**

```text
Input Cost = (Input Tokens / 1,000,000) × Input Price
```

**Output Cost:**

```text
Output Cost = (Output Tokens / 1,000,000) × Output Price
```

**Total Estimated Cost:**

```text
Total Cost = Input Cost + Output Cost
```

Model pricing is maintained in a configurable Python dictionary, allowing developers to add supported models and their corresponding input/output prices.

**Important:** These calculations represent estimated costs based on manually configured standard token pricing. They do not necessarily represent the final billed amount, which may depend on additional API features, caching, discounts, or other pricing rules.

## Session Statistics

The application maintains cumulative statistics during each execution.

The following metrics are tracked:

- Total number of successful requests with available usage information.
- Cumulative input tokens.
- Cumulative output tokens.
- Cumulative total tokens.
- Cumulative estimated API cost for requests with configured pricing.

All statistics are maintained in memory and reset when a new application session starts.

## Learning Objectives

This project demonstrates practical concepts commonly used in Generative AI application development:

- Working with REST APIs through Python SDKs.
- API authentication and environment variable management.
- Sending structured chat completion requests.
- Processing API response objects.
- Extracting token usage information.
- Implementing configurable cost calculation logic.
- Working with Python functions and dictionaries.
- Managing repeated API requests using loops.
- Implementing basic error handling.
- Applying modular project architecture and separation of concerns.

## Future Improvements

Potential enhancements for future versions include:

- Persistent usage history using CSV or JSON files.
- Interactive cost and token usage dashboards.
- Support for additional LLM providers and APIs.
- Automatic model pricing configuration.
- Advanced logging and request monitoring.
- Unit testing with pytest.
- Average token consumption and cost per request.
- Session comparison and historical usage analytics.

## Author

**Ahmed Gaber**

Computers & AI | Bioinformatics | Data Engineering | Generative AI

GitHub: https://github.com/YOUR_USERNAME

---

## License

This project is intended for educational and learning purposes.

A license has not yet been assigned. Please check the repository for licensing terms before reusing or distributing the code.