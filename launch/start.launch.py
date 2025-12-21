
import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch.conditions import IfCondition
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():

    pkg_turtlebot3_gazebo = get_package_share_directory('turtlebot3_gazebo')
    pkg_slam_toolbox = get_package_share_directory('slam_toolbox')
    pkg_nagy = get_package_share_directory('nagy')


    verzio_arg = DeclareLaunchArgument(
        'verzio',
        default_value='2',
        description='Válaszd ki az explorert: 0(simuláció),2,3'
    )

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_turtlebot3_gazebo, 'launch', 'turtlebot3_world.launch.py')
        )
    )


    slam = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_slam_toolbox, 'launch', 'online_async_launch.py')
        ),
        launch_arguments={'use_sim_time': 'True'}.items()
    )


    rviz_config_dir = os.path.join(get_package_share_directory('turtlebot3_navigation2'), 'rviz', 'tb3_navigation2.rviz')
    

    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config_dir],
        output='screen'
    )

    node_explorer_2 = Node(
        package='nagy',
        executable='explorer_2',
        name='explorer_node',
        output='screen',
        condition=IfCondition(PythonExpression(["'", LaunchConfiguration('verzio'), "' == '2'"]))
    )

    node_explorer_3 = Node(
        package='nagy',
        executable='explorer_3',
        name='explorer_node',
        output='screen',
        condition=IfCondition(PythonExpression(["'", LaunchConfiguration('verzio'), "' == '3'"]))
    )

    return LaunchDescription([
        verzio_arg,
        gazebo,
        slam,
        rviz,
        node_explorer_2,
        node_explorer_3
    ])
