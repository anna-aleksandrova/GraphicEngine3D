import numpy as np

from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.model.Cube import Cube
from src.engine.model.Vector import Vector
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import Vec3
from src.math.Vec4 import Vec4, vertex

CUBE_KEY = "cube"
AXIS_KEY = "random_axis"

if __name__ == '__main__':
    animated_scene = AnimatedScene(
        title="Task 5: Randomized Rotation and Translation",
        image_size=(10, 10),
        coordinate_rect=(-10, -10, -10, 10, 10, 10),
        grid_show=True
    )

    cube = Cube(alpha=0.3, color="cyan", edge_color="blue")
    cube.show_local_frame()
    animated_scene[CUBE_KEY] = cube

    rx, ry, rz = np.random.uniform(-1.0, 1.0, 3)
    axis_vec = Vec4(rx, ry, rz)

    axis_line = Vector(
        vertex(0, 0, 0),
        vertex(*(axis_vec.normalized() * 5).xyz),
        color="red",
        linewidth=2.0
    )
    animated_scene[AXIS_KEY] = axis_line

    angle_deg = np.random.uniform(10.0, 90.0)
    frames_num = 60

    animation_rot = RotationAnimation(
        end=np.radians(angle_deg),
        axis=axis_vec.normalized(),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    tx, ty, tz = np.random.uniform(-5.0, 5.0, 3)

    animation_trans = TranslationAnimation(
        end=Vec3(tx, ty, tz),
        frames=frames_num,
        channel=CUBE_KEY,
        apply_geometry_transformation_on_finish=True
    )

    animated_scene.add_animations(animation_rot, animation_trans)
    animated_scene.show()