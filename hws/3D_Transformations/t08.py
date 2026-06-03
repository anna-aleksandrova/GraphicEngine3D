import numpy as np

from src.engine.animation.RotationAnimation import RotationAnimation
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
        title="Task 8: Arbitrary Axis Pivot Rotation and Translation",
        image_size=(10, 10),
        coordinate_rect=(-4, -6, -4, 8, 8, 8),
        grid_show=True
    )

    cube = Cube(alpha=0.3, color="cyan", edge_color="blue")
    cube.show_local_frame()
    animated_scene[CUBE_KEY] = cube

    pivot = Vec3(2.0, 3.0, 4.0)
    axis_dir = Vec4(1.0, 1.0, 1.0).normalized()

    start_pt = pivot - axis_dir.xyz * 4.0
    end_pt = pivot + axis_dir.xyz * 4.0

    pivot_axis = Vector(
        vertex(*(start_pt.xyz)),
        vertex(*(end_pt.xyz)),
        color="red",
        linewidth=2.0
    )
    animated_scene[PIVOT_AXIS_KEY] = pivot_axis

    frames_num = 45

    animation_to_origin = TranslationAnimation(
        end=Vec3(-pivot.x, -pivot.y, -pivot.z),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animation_rot_arb = RotationAnimation(
        end=np.radians(90),
        axis=axis_dir,
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animation_to_pivot = TranslationAnimation(
        end=pivot,
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animation_final_trans = TranslationAnimation(
        end=Vec3(0.0, -3.0, 2.0),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animated_scene.add_animations(
        animation_to_origin,
        animation_rot_arb,
        animation_to_pivot,
        animation_final_trans
    )

    animated_scene.show()