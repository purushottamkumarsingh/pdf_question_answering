import os

project_name = "pdf_rag_project"

folders = [
    project_name,
    f"{project_name}/data/pdf",
    f"{project_name}/artifacts/raw_data",
    f"{project_name}/artifacts/processed_data",
    f"{project_name}/artifacts/vector_store",
    f"{project_name}/logs",
    f"{project_name}/notebooks",
    
    f"{project_name}/src",
    f"{project_name}/src/utils",
    f"{project_name}/src/components",
    f"{project_name}/src/pipeline",
    f"{project_name}/src/frontend"
]

files = [
    f"{project_name}/app.py",
    f"{project_name}/setup.py",
    f"{project_name}/requirements.txt",
    f"{project_name}/README.md",

    f"{project_name}/src/__init__.py",
    f"{project_name}/src/logger.py",
    f"{project_name}/src/exception.py",

    f"{project_name}/src/utils/helper.py",

    f"{project_name}/src/components/data_ingestion.py",
    f"{project_name}/src/components/text_splitter.py",
    f"{project_name}/src/components/embedding.py",
    f"{project_name}/src/components/vector_store.py",
    f"{project_name}/src/components/retriever.py",
    f"{project_name}/src/components/summarizer.py",

    f"{project_name}/src/pipeline/ingestion_pipeline.py",
    f"{project_name}/src/pipeline/rag_pipeline.py",

    f"{project_name}/src/frontend/streamlit_app.py",

    f"{project_name}/notebooks/experiments.ipynb",
]

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Create files
for file in files:
    with open(file, "w") as f:
        pass

print(" Project structure created successfully!")