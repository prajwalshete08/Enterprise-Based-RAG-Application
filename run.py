
import os

structure = {
    "app": [
        "main.py",
        "graph.py",
        "rag.py",
        "vector.py",
        "aws.py",
        "db.py",
        "memory.py",
        "guardrails.py",
        "observability.py",
        "config.py",
        "templates",
        "static"
    ],
    "worker": [
        "ingest.py"
    ],
    "infra": [
        "schema.sql"
    ],
    "scripts": [
        "init_db.py"
    ],
    "docs": [],
    ".github": [
        "workflows"
    ],
    "root_files": [
        "requirements.txt",
        "Dockerfile",
        ".env.example"
    ]
}

def create_structure(base_path="."):

    for folder, files in structure.items():

        if folder == "root_files":
            for file in files:
                file_path = os.path.join(base_path, file)
                open(file_path, "a").close()
            continue

        folder_path = os.path.join(base_path, folder)
        os.makedirs(folder_path, exist_ok=True)

        for file in files:
            path = os.path.join(folder_path, file)

            if "." in file and not file.startswith("."):
                open(path, "a").close()
            else:
                os.makedirs(path, exist_ok=True)

    print("Folder structure created successfully!")

if __name__ == "__main__":
    create_structure()
