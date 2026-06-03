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
        title="Task 10: Complex Transformation with Pivot",
        image_size=(10, 10),
        coordinate_rect=(-5, -2, -2, 6, 8, 6),
        grid_show=True
    )

    cube = Cube(alpha=0.3, color="cyan", edge_color="blue")
    cube.show_local_frame()
    animated_scene[CUBE_KEY] = cube

    pivot_x, pivot_y, pivot_z = 1.0, 1.0, 1.0

    pivot_axis_y = Vector(
        vertex(pivot_x, -2.0, pivot_z),
        vertex(pivot_x, 8.0, pivot_z),
        color="red",
        linewidth=2.0
    )
    animated_scene[PIVOT_AXIS_KEY] = pivot_axis_y

    frames_num = 45

    animation_to_origin = TranslationAnimation(
        end=Vec3(-pivot_x, -pivot_y, -pivot_z),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animation_scale_x = ScaleAnimation(
        end=Vec3(2.0, 1.0, 1.0),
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

    animation_to_pivot = TranslationAnimation(
        end=Vec3(pivot_x, pivot_y, pivot_z),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animation_final_trans = TranslationAnimation(
        end=Vec3(-3.0, 4.0, 2.0),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animated_scene.add_animations(
        animation_to_origin,
        animation_scale_x,
        animation_rot_y,
        animation_to_pivot,
        animation_final_trans
    )

    animated_scene.show()