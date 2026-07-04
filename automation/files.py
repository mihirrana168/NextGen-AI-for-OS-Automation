import os
import subprocess
from pathlib import Path


def create_web_project(project_name="my_project"):

    base_path = Path.cwd() / project_name
    base_path.mkdir(exist_ok=True)

    # Create files
    html_file = base_path / "index.html"
    css_file = base_path / "style.css"
    js_file = base_path / "script.js"

    html_file.write_text("""<!DOCTYPE html>
<html>
<head>
    <title>My Project</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <h1>Hello World</h1>
    <script src="script.js"></script>
</body>
</html>
""")

    css_file.write_text("""body {
    font-family: Arial;
    text-align: center;
}
""")

    js_file.write_text("""console.log("Project Started");
""")

    # Open VS Code in that folder
    subprocess.Popen(["code", str(base_path)])

    return f"Web project '{project_name}' created and opened in VS Code."



def create_file(filename):

    file_path = Path.cwd() / filename

    if not file_path.exists():
        file_path.touch()
        return f"{filename} created successfully."
    else:
        return "File already exists."


def delete_file(filename):

    file_path = Path.cwd() / filename

    if file_path.exists():
        file_path.unlink()
        return f"{filename} deleted successfully."
    else:
        return "File not found."