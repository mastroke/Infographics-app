from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="infographic-py",
    version="0.1.2",
    author="Infographic Python Port",
    description="An Infographic Generation and Rendering Framework, bring words to life!",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/antvis/infographic",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "google-generativeai>=0.3.0",
        "lxml>=4.9.0",
        "pydantic>=2.0.0",
        "pillow>=10.0.0",
        "cairosvg>=2.7.0",
        "culori>=0.0.1",
        "numpy>=1.24.0",
    ],
    extras_require={
        "playground": [
            "flask>=3.0.0",
            "flask-cors>=4.0.0",
        ],
    },
)

