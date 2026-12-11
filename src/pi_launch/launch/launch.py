from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch.actions import LogInfo

import lifecycle_msgs.msg
import os

# import logging
# logging.root.setLevel(logging.DEBUG)

def generate_launch_description():
    share_dir = get_package_share_directory('pi_launch')
    parameter_file = LaunchConfiguration('params_file')

    params_declare = DeclareLaunchArgument(
        'params_file',
        default_value=os.path.join(share_dir, 'params', 'pi_config.yaml'),
        description='FPath to the ROS2 parameters file to use.'
    )

    simple_map = Node(
       package='simple_map',
       executable='simple_map',
       name='simple_map',
       output='screen',
       emulate_tty=True,
       parameters=[parameter_file]
    )

    waveshare_driver = Node(
        package='waveshare_driver',
        executable='waveshare_driver',
        name='waveshare_driver',
        output='screen',
        emulate_tty=True,
        parameters=[parameter_file]
    )

    f710 = Node(
        package='f710',
        executable='f710',
        name='f710',
        output='screen',
        emulate_tty=True,
        parameters=[parameter_file]
    )

    pc_flatten = Node(
        package='pc_flatten',
        executable='pc_flatten',
        name='pc_flatten',
        output='screen',
        emulate_tty=True,
        parameters=[parameter_file]
    )

    waveshare_driver = Node(
        package='waveshare_driver',
        executable='waveshare_driver',
        name='waveshare_driver',
        output='screen',
        emulate_tty=True,
        parameters=[parameter_file]
    )

    synexens_lidar = Node(
        package='synexens_lidar',
        executable='synexens_node',
        name='synexnes_lidar',
        output='screen',
        emulate_tty=True,
        parameters=[parameter_file]
    )

    return LaunchDescription([
        params_declare,
        simple_map,
        pc_flatten,
        f710,
        waveshare_driver,
        synexens_lidar
    ])
