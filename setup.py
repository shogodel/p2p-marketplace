from setuptools import setup, find_packages

setup(
    name='p2p-marketplace',
    version='0.1.0',
    author='Your Name',
    author_email='your.email@example.com',
    description='A peer-to-peer marketplace for esoteric services',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[
        'Flask',
        'SQLAlchemy',
        # Add other dependencies as needed
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'Framework :: Flask',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)