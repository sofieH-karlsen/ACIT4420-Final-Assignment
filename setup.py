from setuptools import setup, find_packages

def read_requirements():
    with open("requirements.txt") as f:
        return f.read().splitlines()

setup(
    name="CourierOptimizer",
    version="0.1",
    packages=find_packages(), # find all packages in the project directory
    py_modules=["main"], # include top-level main.py so console entry point 'main:main' can be imported
    include_package_data=True,
    description="A package for optimizing courier routes and deliveries.",
    author="Sofie Karlsen",
    author_email="sokar8923@oslomet.no",
    install_requires=read_requirements(),
    entry_points={
        'console_scripts': [
            'optimizer = CourierOptimizer.main:main',  # points to main() inside main.py
            'game=GameOfLife.main:main',
        ],
    },
)