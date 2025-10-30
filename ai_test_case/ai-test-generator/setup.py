Sure, here's the proposed content for the file: /ai-test-generator/ai-test-generator/setup.py

from setuptools import setup, find_packages

setup(
    name='ai-test-generator',
    version='0.1.0',
    author='Your Name',
    author_email='your.email@example.com',
    description='AI-based test case generation using a local Ollama model with a Tkinter frontend.',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[
        'openai',
        'selenium',
        'webdriver-manager',
        'beautifulsoup4',
        'requests',
        'tkinter'
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)