import os
from google.genai import types
# from dotenv import load_dotenv
from config import MAX_CHARS

def get_file_content(working_directory, file_path):

    # load_dotenv()
    # MAX_CHARS = int(os.environ.get("MAX_CHARS", 10000))
    
    abs_working_dir = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(working_directory, file_path))
    if not target_file.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(target_file, "r") as file:
            content = file.read(MAX_CHARS)
            remaining_content = file.read(1)
            if remaining_content == "":
                return content
            else:
                return content + f"[...File '{file_path}' truncated at {MAX_CHARS} characters]"
    except Exception as e:
        return f'Error: {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to get the content of, relative to the working directory.",
            ),
        },
    ),
    # required=["file_path"],
    # additionalProperties=False,
)