import numpy as np

from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.model.Cube import Cube
from src.engine.model.Vector import Vector
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import Vec3
from src.math.Vec4 import Vec4, vertex

CUBE_KEY = "cube"
AXIS_KEY = "axis_of_rotation"

if __name__ == '__main__':
    animated_scene = AnimatedScene(
        title="Task 1: Rotation and Translation",
        image_size=(10, 10),
        coordinate_rect=(-2, -2, -2, 5, 5, 5),
        grid_show=True
    )

    cube = Cube(alpha=0.3, color="cyan", edge_color="blue")
    cube.show_local_frame()
    animated_scene[CUBE_KEY] = cube

    axis_vec = Vec4(1, 1, 0)
    axis_line = Vector(
        vertex(0, 0, 0),
        vertex(*(axis_vec * 4).xyz),
        color="red",
        linewidth=2.0
    )
    animated_scene[AXIS_KEY] = axis_line

    frames_num = 60

    animation_rot = RotationAnimation(
        end=np.radians(45),
        axis=axis_vec.normalized(),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animation_trans = TranslationAnimation(
        end=Vec3(2, -1, 3),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animated_scene.add_animations(animation_rot, animation_trans)
    animated_scene.show()