from manim import *


class BlochSphere(ThreeDScene):
    def construct(self):
        # Setup kamera
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)

        # 1. BUAT SPHERE
        sphere = Sphere(radius=2, resolution=(20, 20))
        sphere.set_color(BLUE)
        sphere.set_opacity(0.2)

        # 2. SUMBU X, Y, Z dengan label
        axes_length = 2.5

        # Sumbu Z (vertikal) - |0⟩ dan |1⟩
        z_axis = Arrow3D(
            start=ORIGIN,
            end=axes_length * UP,
            color=RED,
            thickness=0.02
        )
        z_axis_neg = Arrow3D(
            start=ORIGIN,
            end=axes_length * DOWN,
            color=RED,
            thickness=0.02
        )

        # Sumbu X
        x_axis = Arrow3D(
            start=ORIGIN,
            end=axes_length * RIGHT,
            color=GREEN,
            thickness=0.02
        )
        x_axis_neg = Arrow3D(
            start=ORIGIN,
            end=axes_length * LEFT,
            color=GREEN,
            thickness=0.02
        )

        # Sumbu Y
        y_axis = Arrow3D(
            start=ORIGIN,
            end=axes_length * OUT,
            color=YELLOW,
            thickness=0.02
        )
        y_axis_neg = Arrow3D(
            start=ORIGIN,
            end=axes_length * IN,
            color=YELLOW,
            thickness=0.02
        )

        # 3. LABEL BASIS STATES
        label_0 = MathTex(r"|0\rangle", color=RED).scale(0.8)
        label_0.rotate(PI / 2, axis=RIGHT).move_to(2.8 * UP)

        label_1 = MathTex(r"|1\rangle", color=RED).scale(0.8)
        label_1.rotate(PI / 2, axis=RIGHT).move_to(2.8 * DOWN)

        label_plus = MathTex(r"|+\rangle", color=GREEN).scale(0.7)
        label_plus.rotate(PI / 2, axis=RIGHT).move_to(2.8 * RIGHT)

        label_minus = MathTex(r"|-\rangle", color=GREEN).scale(0.7)
        label_minus.rotate(PI / 2, axis=RIGHT).move_to(2.8 * LEFT)

        # 4. STATE VECTOR |ψ⟩
        # Posisi awal (superposisi)
        theta_init = PI / 4  # 45 derajat dari kutub utara
        phi_init = PI / 6  # 30 derajat di bidang XY

        state_vector = Arrow3D(
            start=ORIGIN,
            end=2 * np.array([
                np.sin(theta_init) * np.cos(phi_init),
                np.sin(theta_init) * np.sin(phi_init),
                np.cos(theta_init)
            ]),
            color=YELLOW,
            thickness=0.04
        )

        psi_label = MathTex(r"|\psi\rangle", color=YELLOW).scale(0.9)
        psi_label.rotate(PI / 2, axis=RIGHT)
        psi_label.next_to(state_vector.get_end(), OUT)

        # 5. EQUATOR (lingkaran XY plane)
        equator = Circle(radius=2, color=WHITE)
        equator.set_opacity(0.4)
        equator.rotate(PI / 2, axis=RIGHT)

        # 6. PHASE ANGLE (lingkaran proyeksi pada equator)
        phase_arc = Arc(
            radius=0.5,
            start_angle=0,
            angle=phi_init,
            color=ORANGE
        )
        phase_arc.rotate(PI / 2, axis=RIGHT)

        phi_label = MathTex(r"\phi", color=ORANGE).scale(0.6)
        phi_label.rotate(PI / 2, axis=RIGHT).move_to(0.8 * RIGHT + 0.3 * OUT)

        # 7. THETA ANGLE (dari sumbu Z)
        # Membuat busur di bidang yang berisi Z dan state vector
        theta_arc_points = []
        for t in np.linspace(0, theta_init, 20):
            point = 0.6 * np.array([
                np.sin(t) * np.cos(phi_init),
                np.sin(t) * np.sin(phi_init),
                np.cos(t)
            ])
            theta_arc_points.append(point)

        if len(theta_arc_points) > 1:
            theta_arc = VMobject(color=PINK)
            theta_arc.set_points_as_corners(theta_arc_points)

        theta_label = MathTex(r"\theta", color=PINK).scale(0.6)
        theta_label.rotate(PI / 2, axis=RIGHT)
        theta_label.move_to(0.8 * UP + 0.3 * RIGHT)

        # ANIMASI SEQUENCE
        # Tampilkan sphere
        self.play(Create(sphere), run_time=0.5)

        # Tampilkan sumbu
        self.play(
            Create(z_axis), Create(z_axis_neg),
            Create(x_axis), Create(x_axis_neg),
            Create(y_axis), Create(y_axis_neg),
            run_time=0.8
        )

        # Tampilkan label basis
        self.play(
            Write(label_0), Write(label_1),
            Write(label_plus), Write(label_minus),
            run_time=0.6
        )

        # Tampilkan equator
        self.play(Create(equator), run_time=0.4)

        # Tampilkan state vector
        self.play(Create(state_vector), Write(psi_label), run_time=0.6)

        # Tampilkan sudut theta dan phi
        self.play(
            Create(theta_arc), Write(theta_label),
            Create(phase_arc), Write(phi_label),
            run_time=0.8
        )

        # ROTASI STATE VECTOR
        # Rotasi di sekitar sumbu Z (perubahan fase)
        self.play(
            Rotate(state_vector, angle=PI / 2, axis=UP),
            Rotate(psi_label, angle=PI / 2, axis=UP),
            run_time=1.5,
            rate_func=smooth
        )

        # Rotasi ke kutub utara |0⟩
        self.play(
            state_vector.animate.become(
                Arrow3D(ORIGIN, 2 * UP, color=YELLOW, thickness=0.04)
            ),
            psi_label.animate.move_to(2.5 * UP),
            run_time=1.2
        )

        self.wait(0.5)

        # Rotasi kamera untuk efek 3D
        self.begin_ambient_camera_rotation(rate=0.3)
        self.wait(2)
        self.stop_ambient_camera_rotation()

        self.wait(0.5)