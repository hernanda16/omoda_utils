import os
from launch_ros.actions import Node
from launch import LaunchDescription
from ament_index_python.packages import get_package_share_directory
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_xml.launch_description_sources import XMLLaunchDescriptionSource

from launch.actions import (
    DeclareLaunchArgument,
    ExecuteProcess,
    IncludeLaunchDescription,
    TimerAction,
)

def generate_launch_description():
    robot_state_publisher_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[
            {"robot_description": Command(["xacro ", os.path.join(get_package_share_directory('omoda'), "description", "omoda.urdf")])}
        ],
    )

    joint_state_publisher_node = Node(
        package="joint_state_publisher",
        executable="joint_state_publisher",
        name="joint_state_publisher",
        arguments=[os.path.join(get_package_share_directory('omoda'), "description", "omoda.urdf")],
    )

    tf_map_empty = Node(
        package="tf2_ros",
        executable="static_transform_publisher",
        name="tf_map_empty",
        arguments=["0.00","0.00","0.00","0.00","0.00","0.00","map","odom",
            "--ros-args","--log-level","error",],
        respawn=True,
    )

    hesai_launch_file = os.path.join(
        get_package_share_directory('hesai_ros_driver'), 
        'launch', 'lidar.py'
    )

    leopard_launch_file = os.path.join(
        get_package_share_directory('leopard_driver'),
        'launch', 'multicamera.launch.py'
    )

    rviz2 = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        arguments=["-d",os.path.join(
            get_package_share_directory('omoda'),
            'rviz', 'omoda.rviz'),
            "--ros-args","--log-level","error",]
    )

    return LaunchDescription([
        tf_map_empty,
        robot_state_publisher_node,
        joint_state_publisher_node,

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(hesai_launch_file),
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(leopard_launch_file),
        ),

        rviz2
    ])