import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    # Elérési utak beállítása
    pkg_name = 'nagy'
    pkg_share = get_package_share_directory(pkg_name)
    
    #Az URDF fájl elérési útja
    urdf_file = os.path.join(pkg_share, 'urdf', 'robot.urdf')
    with open(urdf_file, 'r') as infp:
        robot_desc = infp.read()

    #Az RViz beállítás elérési útja
    rviz_config = os.path.join(pkg_share, 'config', 'robot.rviz')

    return LaunchDescription([
        # ROBOT STATE PUBLISHER (A robot teste)
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': robot_desc}],
        ),

        # MOZGATO
        Node(
            package='nagy',
            executable='mozgato',
            name='mozgato_node',
            output='screen',
        ),

        # RVIZ2 (A megjelenítő, betöltve a mentett beállítást)
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            arguments=['-d', rviz_config],
            output='screen',
        ),
    ])
