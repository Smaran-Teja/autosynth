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
    install_requires= requirements,
    extras_require={
        "dev": ["twine>=4.0.2"],
    },
    python_requires=">=3.11",
)
