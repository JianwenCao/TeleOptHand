from setuptools import find_packages, setup

package_name = 'tele_opt_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='jianwen',
    maintainer_email='jianwen@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'hand_tracker_node = tele_opt_pkg.hand_tracker_node:main',
            'hand_simulator_node = tele_opt_pkg.hand_simulator_node:main'
        ],
    },
)
