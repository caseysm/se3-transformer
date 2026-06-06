from setuptools import setup, find_packages

setup(
    name='se3-transformer',
    packages=find_packages(exclude=['tests']),
    include_package_data=True,
    version='1.2.1',
    description='Standalone PyTorch + DGL implementation of SE(3)-Transformers',
    author='Alexandre Milesi',
    author_email='alexandrem@nvidia.com',
    install_requires=[
        'torch>=2.2.0',
        'dgl>=2.5',
        'e3nn>=0.6.0',
    ],
    extras_require={
        'runtime': [
            'pynvml>=11.0.0',
            'dllogger @ git+https://github.com/NVIDIA/dllogger',
        ],
        'wandb': [
            'wandb>=0.20',
        ],
        'test': [
            'pytest',
        ],
    },
)
