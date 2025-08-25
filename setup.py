import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'laser_scara'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/meshes', [
            'meshes/Arm_1_1.stl',
            'meshes/Arm_2_1.stl',
            'meshes/base_link.stl',
            'meshes/orig_base_link.stl',
            'meshes/arm_1.stl',
            'meshes/arm_2.stl'
        ]),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*.urdf')),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*.rviz'))
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='tim',
    maintainer_email='tim@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'joint_state_publisher_node = laser_scara.joint_state_publisher_node:main'
        ],
    },
)
