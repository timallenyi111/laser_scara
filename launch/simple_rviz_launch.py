from launch import LaunchDescription
from launch_ros.actions import Node
import os
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
from ament_index_python.packages import get_package_share_directory



def generate_launch_description():
    urdf_file = os.path.join(
        get_package_share_directory('laser_scara'),
        'urdf',
        'laser_scara.urdf'
    )
    rviz_file = os.path.join(
        get_package_share_directory('laser_scara'),
        'urdf',
        'laser_scara.rviz'
    )


    return LaunchDescription([
        DeclareLaunchArgument(
            name='rviz_config',
            default_value=rviz_file,
            description='Absolute path to rviz config file'
        ),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': open(urdf_file).read()}],
            arguments=[urdf_file]
        ),
        #Node(
        #    package='joint_state_publisher',
        #    executable='joint_state_publisher',
        #    name='joint_state_publisher',
        #    output='screen'
        #),
        Node(
            package='laser_scara',
            executable='joint_state_publisher_node',
            name='joint_state_publisher',
            output='screen'
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            output='screen',
            arguments=['-d',LaunchConfiguration('rviz_config')]
        )
    ])