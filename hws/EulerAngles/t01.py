import numpy as np

from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.ScaleAnimation import ScaleAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import Vec3
from src.math.Vec4 import Vec4

CUBE_KEY = "cube"

if __name__ == '__main__':
    animated_scene = AnimatedScene(
        title="Task 1: Scale, Euler Rotations (XYZ) and Translation",
        image_size=(10, 10),
        coordinate_rect=(-5, -2, -2, 5, 5, 8),
        grid_show=True
    )

    cube = Cube(alpha=0.3, color="cyan", edge_color="blue")
    cube.show_local_frame()
    animated_scene[CUBE_KEY] = cube

    frames_num = 45

    animation_scale = ScaleAnimation(
        end=Vec3(2.0, 0.5, 1.0),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animation_rot_z = RotationAnimation(
        end=np.radians(60),
        axis=Vec4(0, 0, 1),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animation_rot_y = RotationAnimation(
        end=np.radians(45),
        axis=Vec4(0, 1, 0),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animation_rot_x = RotationAnimation(
        end=np.radians(30),
        axis=Vec4(1, 0, 0),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animation_trans = TranslationAnimation(
        end=Vec3(-3.0, 2.0, 5.0),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animated_scene.add_animations(
        animation_scale,
        animation_rot_z,
        animation_rot_y,
        animation_rot_x,
        animation_trans
    )

    animated_scene.show()