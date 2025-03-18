from setuptools import find_packages, setup

with open("app/README.md", "r") as f:
    long_description = f.read()

with open("requirements.txt", "r") as f:
    requirements = [line.strip() for line in f if line.strip() and not line.startswith("#")]

with open('contributors.txt', "r") as f:
    lines = [line.strip() for line in f]
    author_str = lines[0]
    emails_str = lines[1]

setup(
    name="autosynth",
    version="0.0.1",
    description="An LLM-based program synthesis tool",
    package_dir={"": "app"},
    packages=find_packages(where="app"),
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Smaran-Teja/autosynth",
    author=author_str, 
    author_email=emails_str,
    license="",
    classifiers=[],
    install_requires=[
        "annotated-types==0.7.0",
        "anyio==4.6.2.post1",
        "attrs==24.2.0",
        "certifi==2024.8.30",
        "dataclasses==0.6",
        "distro==1.9.0",
        "h11==0.14.0",
        "httpcore==1.0.6",
        "httpx==0.27.2",
        "hypothesis==6.116.0",
        "idna==3.10",
        "iniconfig==2.0.0",
        "jiter==0.7.0",
        "openai==1.53.0",
        "packaging==24.1",
        "pluggy==1.5.0",
        "pydantic==2.9.2",
        "pydantic_core==2.23.4",
        "pytest==8.3.3",
        "python-dotenv==1.0.1",
        "sniffio==1.3.1",
        "sortedcontainers==2.4.0",
        "tqdm==4.66.6",
        "typing==3.7.4.3",
        "typing_extensions==4.12.2",
        "matplotlib==3.10.0",
    ],
    extras_require={
        "dev": ["twine>=4.0.2"],
    },
    python_requires=">=3.11",
)
