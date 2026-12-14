
import os
from dotenv import load_dotenv
from google import genai
from pydantic import ValidationError

from schema import StudentData

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found!")

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

# Sample student information
student_text = """
Rahul is a Computer Engineering student.
He knows Python, Java and SQL.
He has 2 years of experience.
"""

MAX_ATTEMPTS = 3


def generate_student_data(text):

    previous_response = None
    validation_error = None

    for attempt in range(1, MAX_ATTEMPTS + 1):

        print(f"\nAttempt {attempt}/{MAX_ATTEMPTS}")

        if attempt == 1:

            prompt = f"""
            Extract student information from the text below.

            Return JSON containing:
            - name
            - degree
            - skills
            - experience_years

            Follow the provided JSON schema.
            Do not invent missing information.

            Student Information:
            {text}
            """

        else:

            prompt = f"""
            Your previous JSON response failed validation.

            Original student information:
            {text}

            Previous incorrect response:
            {previous_response}

            Validation error:
            {validation_error}

            Correct the response.

            Return only corrected JSON.
            Follow the required schema.
            Do not invent missing information.
            """

        try:

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config={
                    "response_mime_type": "application/json",
                    "response_json_schema": StudentData.model_json_schema()
                }
            )

            previous_response = response.text

            # Validate JSON using Pydantic
            student = StudentData.model_validate_json(
                response.text
            )

            print("Validation successful!")

            return student

        except ValidationError as error:

            validation_error = str(error)

            print("Validation failed!")
            print(validation_error)

    raise ValueError(
        f"Unable to generate valid data after {MAX_ATTEMPTS} attempts."
    )


# Execute program
try:

    student = generate_student_data(student_text)

    print("\nFinal Validated Student Data:")
    print(student.model_dump_json(indent=4))

except Exception as error:

    print("\nProject failed:", error)