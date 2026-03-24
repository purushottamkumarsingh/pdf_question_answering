from setuptools import find_packages, setup


def get_requirements(file_path):
    with open(file_path) as file:
        requirements = file.readlines()
        requirements = [req.replace("\n", "") for req in requirements]
    return requirements


setup(
    name="pdf_rag_project",
    version="0.0.1",
    author="Purushottam",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt")
)