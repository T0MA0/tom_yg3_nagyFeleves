import os
from glob import glob
from setuptools import setup

package_name = 'nagy'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    	(os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*.urdf')),
        (os.path.join('share', package_name, 'config'), glob('config/*.rviz')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='tomasoczkibence',
    maintainer_email='bencetomasoczki@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
		'mozgato = nagy.mozgato:main',
		'explorer_1 = nagy.explorer:main',
                'explorer_2 = nagy.explorer_2:main',
            	'explorer_3 = nagy.explorer_3:main',
        ],
    },
)
