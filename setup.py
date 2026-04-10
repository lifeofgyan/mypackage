from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="mypackage",
    version="0.1",
    packages=find_packages(exclude=["tests"]),
    license="MIT",
    description="EDSA example python package",
    long_description=long_description,
    long_description_content_type="text/markdown",
    install_requires=["numpy"],
    url="https://github.com/yourusername/mypackage",
    author="Your Name",
    author_email="you@example.com",
)