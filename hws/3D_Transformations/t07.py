import numpy as np

from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.ScaleAnimation import ScaleAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.model.Cube import Cube
from src.engine.model.Vector import Vector
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import Vec3
from src.math.Vec4 import Vec4, vertex

CUBE_KEY = "cube"
PIVOT_AXIS_KEY = "pivot_axis"

if __name__ == '__main__':
    animated_scene = AnimatedScene(
        title="Task 7: Pivot Scale and Rotation",
        image_size=(10, 10),
        coordinate_rect=(-3, -3, -3, 6, 6, 12),
        grid_show=True
    )

    cube = Cube(alpha=0.3, color="cyan", edge_color="blue")
    cube.show_local_frame()
    animated_scene[CUBE_KEY] = cube

    pivot_x, pivot_y, pivot_z = 1.0, 2.0, 3.0

    pivot_axis = Vector(
        vertex(pivot_x, pivot_y, -2.0),
        vertex(pivot_x, pivot_y, 8.0),
        color="red",
        linewidth=2.0
    )
    animated_scene[PIVOT_AXIS_KEY] = pivot_axis

    frames_num = 45

    animation_to_origin = TranslationAnimation(
        end=Vec3(-pivot_x, -pivot_y, -pivot_z),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animation_scale_z = ScaleAnimation(
        end=Vec3(1.0, 1.0, 3.0),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animation_rot_z = RotationAnimation(
        end=np.radians(30),
        axis=Vec4(0, 0, 1),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animation_to_pivot = TranslationAnimation(
        end=Vec3(pivot_x, pivot_y, pivot_z),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animated_scene.add_animations(
        animation_to_origin,
        animation_scale_z,
        animation_rot_z,
        animation_to_pivot
    )

    animated_scene.show()