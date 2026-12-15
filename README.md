# Structured Output Using Gemini API and Pydantic

## 1. Project Overview

This project demonstrates how to generate structured JSON output using Google's Gemini API and validate the generated data using Pydantic.

Instead of relying on free-form AI responses, the application follows a predefined schema to ensure that the generated information contains the required fields and correct data types.

## 2. Technologies Used

- Python 3.12
- Google Gemini API
- Google GenAI SDK
- Pydantic
- Python-dotenv

## 3. Project Structure

```text
structured-output-project/
│
├── main.py
├── schema.py
├── test_schema.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 4. How It Works

1. Student information is provided as input.
2. Gemini extracts the relevant information.
3. The model generates JSON following the defined schema.
4. Pydantic validates the generated JSON.
5. If validation fails, the application retries up to three times.
6. If all attempts fail, the application displays an error.

## 5. Data Schema

The application expects four fields:

| Field | Data Type | Validation |
|---|---|---|
| name | String | Required |
| degree | String | Required |
| skills | List of strings | Required |
| experience_years | Integer | Must be non-negative |

Additional fields are not permitted.

## 6. Setup Instructions

### Step 1: Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd structured-output-project
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Obtain an API key from Google AI Studio.

### Step 5: Run the application

```bash
python main.py
```

## 7. Validation and Error Handling

Pydantic validates the generated JSON against the predefined schema.

The application implements a maximum of three attempts. If validation fails, the error and previous response are included in the next prompt to request a correction.

If validation continues to fail, the application stops and displays an error.

## 8. Example Output

```json
{
    "name": "Rahul",
    "degree": "Computer Engineering",
    "skills": [
        "Python",
        "Java",
        "SQL"
    ],
    "experience_years": 2
}
```

## 9. Running Automated Tests

Run the following command:

```bash
python test_schema.py
```

The project includes four automated tests:

| Test Case                       | Expected Behaviour |
                              
| Valid student data              | Accepted |
| Invalid experience data type    | Rejected |
| Additional unexpected field     | Rejected |
| Negative experience value       | Rejected |

The tests use Python's built-in `unittest` framework and Pydantic's `ValidationError` to verify schema enforcement.

**Latest test result:** 4 tests passed successfully.

## 10. Security Note

Never upload your `.env` file or expose your Gemini API key.

The API key is loaded using Python-dotenv and should remain private.