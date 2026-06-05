import numpy as np

from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec4 import Vec4

if __name__ == '__main__':
    animated_scene = AnimatedScene(
        title="Task 6: Gimbal Lock (Euler Lerp Trajectory)",
        image_size=(10, 10),
        coordinate_rect=(-1, -1, -1, 3, 3, 3),
        grid_show=True
    )

    steps = 11
    frames_num = 45

    for i in range(steps):
        t = i / (steps - 1)
        theta = np.radians(t * 90)

        cube_key = f"cube_step_{i}"

        if i == 0:
            cube = Cube(alpha=0.6, color="green", edge_color="darkgreen")
        elif i == steps - 1:
            cube = Cube(alpha=0.6, color="red", edge_color="darkred")
        else:
            cube = Cube(alpha=0.15, color="cyan", edge_color="blue")

        cube.show_local_frame()
        animated_scene[cube_key] = cube

        if theta > 0:
            anim_x = RotationAnimation(
                end=theta, axis=Vec4(1, 0, 0), frames=frames_num,
                channel=cube_key, apply_geometry_transformation_on_finish=True
            )
            anim_y = RotationAnimation(
                end=theta, axis=Vec4(0, 1, 0), frames=frames_num,
                channel=cube_key, apply_geometry_transformation_on_finish=True
            )
            anim_z = RotationAnimation(
                end=theta, axis=Vec4(0, 0, 1), frames=frames_num,
                channel=cube_key, apply_geometry_transformation_on_finish=True
            )

            animated_scene.add_animations(anim_x, anim_y, anim_z)

    animated_scene.show()
