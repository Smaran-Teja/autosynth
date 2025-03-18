from setuptools import find_packages, setup

with open("app/README.md", "r") as f:
    long_description = f.read()

setup(
    name="autosynth",
    version="0.0.1",
    description="An LLM-based program synthesis tool",
    package_dir={"": "app"},
    packages=find_packages(where="app"),
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Smaran-Teja/autosynth",
    author="Smaran Teja",
    author_email="smaranteja32@gmail.com",
    license="",
    classifiers=[],
    install_requires=["bson >= 0.5.10"],
    extras_require={
        "dev": ["pytest>=7.0", "twine>=4.0.2"],
    },
    python_requires=">=3.11",
)