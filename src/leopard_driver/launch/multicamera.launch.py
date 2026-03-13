"""Launch the all camera."""

import os

import ament_index_python.packages
import launch
import launch_ros.actions
import yaml


def generate_launch_description():
    driver_share_dir = ament_index_python.packages.get_package_share_directory(
        "leopard_driver"
    )
    driver_params_file = os.path.join(driver_share_dir, "configs", "camera_driver.yaml")

    camera_driver_node1 = launch_ros.actions.Node(
        package="v4l2_camera",
        executable="v4l2_camera_node",
        name="camera_node",
        namespace="camera_left",
        output="both",
        parameters=[driver_params_file],
    )

    camera_driver_node2 = launch_ros.actions.Node(
        package="v4l2_camera",
        executable="v4l2_camera_node",
        name="camera_node",
        namespace="camera_center",
        output="both",
        parameters=[driver_params_file],
    )

    camera_driver_node3 = launch_ros.actions.Node(
        package="v4l2_camera",
        executable="v4l2_camera_node",
        name="camera_node",
        namespace="camera_right",
        output="both",
        parameters=[driver_params_file],
    )

    ## Undistord Image
    camera_rectify_node1 = launch_ros.actions.Node(
        package="image_proc",
        executable="rectify_node",
        name="rectify_node",
        namespace="camera_right",
        output="both",
        remappings=[
                ('image', 'image_raw')
            ]
    )

    camera_rectify_node2 = launch_ros.actions.Node(
        package="image_proc",
        executable="rectify_node",
        name="rectify_node",
        namespace="camera_center",
        output="both",
        remappings=[
                ('image', 'image_raw')
            ],
    )

    camera_rectify_node3 = launch_ros.actions.Node(
        package="image_proc",
        executable="rectify_node",
        name="rectify_node",
        namespace="camera_left",
        output="both",
        remappings=[
                ('image', 'image_raw')
            ],
    )

    # image_merger = launch_ros.actions.Node(
    #     package="ros2_panorama",
    #     executable="image_merger",
    #     output='both',
    #     # remappings=[
    #     #     ("panorama", "/panorama"),
    #     #     ("camera_left", "/camera_left/image_rect/compressed"),
    #     #     ("camera_center", "/camera_center/image_rect/compressed"),
    #     #     ("camera_right", "/camera_right/image_rect/compressed"),
    #     # ],
    #      remappings=[
    #         ("panorama", "/panorama"),
    #         ("camera_left", "/camera_left/image_rect"),
    #         ("camera_center", "/camera_center/image_rect"),
    #         ("camera_right", "/camera_right/image_rect"),
    #     ],
    # )

    # panorama_converter_node = launch_ros.actions.Node(
    #     package="image_to_base64",
    #     executable="image_to_base64",
    #     name="bird_eye_converter",
    #     arguments=[
    #         "--sub_topic",
    #         "/panorama",
    #         "--pub_topic",
    #         "panorama/converted",
    #     ],
    # )

    # bird_eye_converter_node = launch_ros.actions.Node(
    #     package="image_to_base64",
    #     executable="image_to_base64",
    #     name="bird_eye_converter",
    #     arguments=[
    #         "--sub_topic",
    #         "/warp",
    #         "--pub_topic",
    #         "warp/converted",
    #     ],
    # )


    return launch.LaunchDescription(
        [
            # camera_driver_node1,
            camera_driver_node2,
            # camera_driver_node3,

            #camera_rectify_node1,
            camera_rectify_node2,
            #camera_rectify_node3,
            # image_merger,

            # panorama_converter_node,
            # bird_eye_converter_node,
        ]
    )
