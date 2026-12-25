import math
import tkinter as tk
from tkinter import ttk, messagebox

import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class MatrixVisualizerApp:

    def __init__(self, root):
        self.root = root
        self.root.title("2D Matrix Transformation Visualizer")
        self.root.geometry("1200x880")
        self.root.minsize(1000, 720)

        self.shapes = {
            "Triangle": np.array([
                [1.0, 4.0, 2.0],
                [1.0, 1.0, 4.0],
                [1.0, 1.0, 1.0]
            ]),

            "Rectangle": np.array([
                [1.0, 4.0, 4.0, 1.0],
                [1.0, 1.0, 3.0, 3.0],
                [1.0, 1.0, 1.0, 1.0]
            ])
        }

        self.original_points = self.shapes["Triangle"].copy()
        self.current_points = self.original_points.copy()
        self.total_matrix = np.eye(3)
        self.last_matrix = np.eye(3)
        self.last_operation = "No transformation applied yet"

        self.build_interface()
        self.update_display()

    def build_interface(self):

        heading = ttk.Label(
            self.root,
            text="2D MATRIX TRANSFORMATION VISUALIZER",
            font=("Arial", 19, "bold")
        )
        heading.pack(pady=(10, 2))

        subtitle = ttk.Label(
            self.root,
            text="Explore translation, rotation, scaling, shearing and inverse matrices"
        )
        subtitle.pack(pady=(0, 8))

        # Shape selection
        shape_frame = ttk.LabelFrame(
            self.root, text="1. Select a shape", padding=8
        )
        shape_frame.pack(fill="x", padx=12, pady=4)

        ttk.Label(shape_frame, text="Object:").pack(
            side="left", padx=(2, 8)
        )

        self.shape_var = tk.StringVar(value="Triangle")

        self.shape_combo = ttk.Combobox(
            shape_frame,
            textvariable=self.shape_var,
            values=["Triangle", "Rectangle"],
            state="readonly",
            width=16
        )
        self.shape_combo.pack(side="left")
        self.shape_combo.bind(
            "<<ComboboxSelected>>", self.change_shape
        )

        ttk.Label(
            shape_frame,
            text="Changing the shape resets the current transformations."
        ).pack(side="left", padx=12)

        # Input sections
        inputs_frame = ttk.LabelFrame(
            self.root,
            text="2. Enter transformation values",
            padding=7
        )
        inputs_frame.pack(fill="x", padx=12, pady=4)

        # Translation
        translation_frame = ttk.LabelFrame(
            inputs_frame, text="Translation", padding=7
        )
        translation_frame.pack(
            side="left", fill="both", expand=True, padx=4
        )

        self.dx_entry = self.add_entry(
            translation_frame, "Move X:", "3", 0
        )
        self.dy_entry = self.add_entry(
            translation_frame, "Move Y:", "2", 1
        )

        # Rotation
        rotation_frame = ttk.LabelFrame(
            inputs_frame, text="Rotation", padding=7
        )
        rotation_frame.pack(
            side="left", fill="both", expand=True, padx=4
        )

        self.angle_entry = self.add_entry(
            rotation_frame, "Angle (degrees):", "90", 0
        )

        ttk.Label(
            rotation_frame,
            text="Positive = anticlockwise"
        ).grid(row=1, column=0, columnspan=2, sticky="w")

        # Scaling
        scaling_frame = ttk.LabelFrame(
            inputs_frame, text="Scaling", padding=7
        )
        scaling_frame.pack(
            side="left", fill="both", expand=True, padx=4
        )

        self.sx_entry = self.add_entry(
            scaling_frame, "X factor:", "2", 0
        )
        self.sy_entry = self.add_entry(
            scaling_frame, "Y factor:", "2", 1
        )

        # Shearing
        shearing_frame = ttk.LabelFrame(
            inputs_frame, text="Shearing", padding=7
        )
        shearing_frame.pack(
            side="left", fill="both", expand=True, padx=4
        )

        self.shx_entry = self.add_entry(
            shearing_frame, "X shear:", "1", 0
        )
        self.shy_entry = self.add_entry(
            shearing_frame, "Y shear:", "0", 1
        )

        # Buttons
        buttons_frame = ttk.LabelFrame(
            self.root, text="3. Apply an operation", padding=8
        )
        buttons_frame.pack(fill="x", padx=12, pady=4)

        button_specs = [
            ("Apply Translation", self.translate),
            ("Apply Rotation", self.rotate),
            ("Apply Scaling", self.scale),
            ("Apply Shearing", self.shear),
            ("Recover Original", self.recover),
            ("Reset", self.reset)
        ]

        for label, command in button_specs:
            ttk.Button(
                buttons_frame,
                text=label,
                command=command
            ).pack(
                side="left",
                expand=True,
                fill="x",
                padx=3,
                pady=2
            )

        # Three graphs
        graph_frame = ttk.LabelFrame(
            self.root, text="4. Compare the shapes", padding=5
        )
        graph_frame.pack(
            fill="both", expand=True, padx=12, pady=4
        )

        self.figure = Figure(figsize=(11.5, 3.5), dpi=90)

        self.axes = [
            self.figure.add_subplot(1, 3, 1),
            self.figure.add_subplot(1, 3, 2),
            self.figure.add_subplot(1, 3, 3)
        ]

        self.figure.tight_layout(pad=2.5)

        self.canvas = FigureCanvasTkAgg(
            self.figure, master=graph_frame
        )

        self.canvas.get_tk_widget().pack(
            fill="both", expand=True
        )

        # Mathematical information
        details_frame = ttk.LabelFrame(
            self.root,
            text="5. Matrices and coordinates",
            padding=5
        )
        details_frame.pack(
            fill="x", padx=12, pady=(4, 2)
        )

        text_frame = ttk.Frame(details_frame)
        text_frame.pack(fill="both", expand=True)

        self.details = tk.Text(
            text_frame,
            height=9,
            wrap="none",
            font=("Consolas", 9),
            state="disabled"
        )

        scrollbar_y = ttk.Scrollbar(
            text_frame,
            orient="vertical",
            command=self.details.yview
        )

        scrollbar_x = ttk.Scrollbar(
            text_frame,
            orient="horizontal",
            command=self.details.xview
        )

        self.details.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        self.details.grid(
            row=0, column=0, sticky="nsew"
        )

        scrollbar_y.grid(
            row=0, column=1, sticky="ns"
        )

        scrollbar_x.grid(
            row=1, column=0, sticky="ew"
        )

        text_frame.rowconfigure(0, weight=1)
        text_frame.columnconfigure(0, weight=1)

        self.status_var = tk.StringVar(
            value="Ready. Choose a shape and apply a transformation."
        )

        status = ttk.Label(
            self.root,
            textvariable=self.status_var,
            font=("Arial", 10, "bold"),
            anchor="w"
        )

        status.pack(
            fill="x", padx=15, pady=(3, 8)
        )

    @staticmethod
    def add_entry(parent, label, default_value, row):

        ttk.Label(
            parent, text=label
        ).grid(
            row=row, column=0,
            sticky="w", padx=(0, 5), pady=2
        )

        entry = ttk.Entry(parent, width=9)
        entry.insert(0, default_value)

        entry.grid(
            row=row, column=1,
            sticky="ew", pady=2
        )

        parent.columnconfigure(1, weight=1)

        return entry

    @staticmethod
    def read_number(entry, label):

        raw_value = entry.get().strip()

        try:
            value = float(raw_value)
        except ValueError as exc:
            raise ValueError(
                f"{label} must be a valid number."
            ) from exc

        if not math.isfinite(value):
            raise ValueError(
                f"{label} must be a finite number."
            )

        return value

    def change_shape(self, event=None):

        self.original_points = self.shapes[
            self.shape_var.get()
        ].copy()

        self.current_points = self.original_points.copy()
        self.total_matrix = np.eye(3)
        self.last_matrix = np.eye(3)

        self.last_operation = "Shape changed; transformations reset"

        self.status_var.set(
            f"Selected {self.shape_var.get()}. Transformations reset."
        )

        self.update_display()

    def apply_transform(self, matrix, operation_name):

        if not np.all(np.isfinite(matrix)):
            messagebox.showerror(
                "Invalid transformation",
                "The matrix contains an invalid value."
            )
            return

        candidate_points = matrix @ self.current_points
        candidate_total = matrix @ self.total_matrix

        if (
            not np.all(np.isfinite(candidate_points))
            or not np.all(np.isfinite(candidate_total))
        ):
            messagebox.showerror(
                "Invalid transformation",
                "The result is too large to display."
            )
            return

        self.current_points = candidate_points
        self.total_matrix = candidate_total
        self.last_matrix = matrix.copy()
        self.last_operation = operation_name

        self.status_var.set(
            f"{operation_name} applied successfully."
        )

        self.update_display()

    def translate(self):

        try:
            dx = self.read_number(
                self.dx_entry, "Move X"
            )
            dy = self.read_number(
                self.dy_entry, "Move Y"
            )

            matrix = np.array([
                [1, 0, dx],
                [0, 1, dy],
                [0, 0, 1]
            ], dtype=float)

            self.apply_transform(matrix, "Translation")

        except ValueError as error:
            messagebox.showerror(
                "Check your input", str(error)
            )

    def rotate(self):

        try:
            angle = self.read_number(
                self.angle_entry, "Angle"
            )

            radians = math.radians(angle)

            cosine = math.cos(radians)
            sine = math.sin(radians)

            matrix = np.array([
                [cosine, -sine, 0],
                [sine, cosine, 0],
                [0, 0, 1]
            ], dtype=float)

            self.apply_transform(
                matrix,
                f"Rotation ({angle:g} degrees anticlockwise)"
            )

        except ValueError as error:
            messagebox.showerror(
                "Check your input", str(error)
            )

    def scale(self):

        try:
            sx = self.read_number(
                self.sx_entry, "X scaling factor"
            )

            sy = self.read_number(
                self.sy_entry, "Y scaling factor"
            )

            if sx == 0 or sy == 0:
                raise ValueError(
                    "For inverse recovery, scaling factors cannot be zero."
                )

            matrix = np.array([
                [sx, 0, 0],
                [0, sy, 0],
                [0, 0, 1]
            ], dtype=float)

            self.apply_transform(matrix, "Scaling")

        except ValueError as error:
            messagebox.showerror(
                "Check your input", str(error)
            )

    def shear(self):

        try:
            shx = self.read_number(
                self.shx_entry, "X shear"
            )

            shy = self.read_number(
                self.shy_entry, "Y shear"
            )

            matrix = np.array([
                [1, shx, 0],
                [shy, 1, 0],
                [0, 0, 1]
            ], dtype=float)

            if abs(1 - shx * shy) < 1e-12:
                raise ValueError(
                    "These shear values make the matrix non-invertible. "
                    "Choose values where X shear multiplied by Y shear "
                    "is not 1."
                )

            self.apply_transform(matrix, "Shearing")

        except ValueError as error:
            messagebox.showerror(
                "Check your input", str(error)
            )

    def recover(self):

        try:
            inverse_matrix = np.linalg.inv(
                self.total_matrix
            )

            recovered_points = (
                inverse_matrix @ self.current_points
            )

        except np.linalg.LinAlgError:
            messagebox.showerror(
                "Cannot recover",
                "The combined transformation matrix has no inverse. "
                "Press Reset and use different values."
            )
            return

        self.current_points = recovered_points
        self.total_matrix = np.eye(3)
        self.last_matrix = inverse_matrix
        self.last_operation = "Inverse transformation applied"

        if np.allclose(
            self.current_points, self.original_points
        ):
            self.status_var.set(
                "Success! The inverse matrix recovered the original shape."
            )
        else:
            self.status_var.set(
                "Recovery completed, but coordinates need checking."
            )

        self.update_display()

    def reset(self):

        self.current_points = self.original_points.copy()
        self.total_matrix = np.eye(3)
        self.last_matrix = np.eye(3)
        self.last_operation = "Reset"

        self.status_var.set(
            "Reset complete. The original shape is displayed."
        )

        self.update_display()

    @staticmethod
    def closed_xy(points):

        x_values = list(points[0]) + [points[0, 0]]
        y_values = list(points[1]) + [points[1, 0]]

        return x_values, y_values

    @staticmethod
    def coordinate_text(points):

        rows = []

        for index in range(points.shape[1]):

            x_value = points[0, index]
            y_value = points[1, index]

            rows.append(
                f"P{index + 1}=({x_value:.3f}, {y_value:.3f})"
            )

        return "  ".join(rows)

    def update_display(self):

        recovered_preview = None
        inverse_preview = None

        try:
            inverse_preview = np.linalg.inv(
                self.total_matrix
            )

            recovered_preview = (
                inverse_preview @ self.current_points
            )

        except np.linalg.LinAlgError:
            pass

        graph_items = [
            self.original_points,
            self.current_points
        ]

        if recovered_preview is not None:
            graph_items.append(recovered_preview)

        all_x = np.concatenate([
            item[0] for item in graph_items
        ])

        all_y = np.concatenate([
            item[1] for item in graph_items
        ])

        x_min = float(np.min(all_x))
        x_max = float(np.max(all_x))

        y_min = float(np.min(all_y))
        y_max = float(np.max(all_y))

        x_span = max(x_max - x_min, 4.0)
        y_span = max(y_max - y_min, 4.0)

        x_padding = x_span * 0.18
        y_padding = y_span * 0.18

        x_limits = (
            x_min - x_padding,
            x_max + x_padding
        )

        y_limits = (
            y_min - y_padding,
            y_max + y_padding
        )

        graph_titles = [
            "Original shape",
            "Transformed shape",
            "Recovered preview"
        ]

        graph_data = [
            self.original_points,
            self.current_points,
            recovered_preview
        ]

        for axis, title, points in zip(
            self.axes, graph_titles, graph_data
        ):

            axis.clear()

            axis.set_title(
                title, fontsize=10, fontweight="bold"
            )

            axis.set_xlabel("X-axis")
            axis.set_ylabel("Y-axis")

            axis.grid(
                True, linestyle=":", alpha=0.7
            )

            axis.axhline(0, linewidth=0.7, alpha=0.5)
            axis.axvline(0, linewidth=0.7, alpha=0.5)

            axis.set_xlim(x_limits)
            axis.set_ylim(y_limits)

            axis.set_aspect(
                "equal", adjustable="box"
            )

            if points is None:

                axis.text(
                    0.5, 0.5,
                    "No inverse exists\nfor this matrix",
                    transform=axis.transAxes,
                    ha="center",
                    va="center"
                )

                continue

            x_values, y_values = self.closed_xy(points)

            axis.plot(
                x_values, y_values,
                marker="o", linewidth=2
            )

            for index in range(points.shape[1]):

                axis.annotate(
                    chr(65 + index),
                    (points[0, index], points[1, index]),
                    xytext=(5, 5),
                    textcoords="offset points",
                    fontsize=9
                )

        self.canvas.draw_idle()

        lines = [
            f"Selected shape: {self.shape_var.get()}",
            f"Last operation: {self.last_operation}",
            "",
            "LAST TRANSFORMATION MATRIX:",
            np.array2string(self.last_matrix, precision=4, suppress_small=True),
            "",
            "COMBINED TRANSFORMATION MATRIX:",
            np.array2string(self.total_matrix, precision=4, suppress_small=True),
            "",
            "CURRENT COORDINATES:",
            self.coordinate_text(self.current_points),
            "",
            "ORIGINAL COORDINATES:",
            self.coordinate_text(self.original_points),
            ""
        ]

        if inverse_preview is not None:
            lines.extend([
                "INVERSE OF COMBINED MATRIX:",
                np.array2string(
                    inverse_preview, precision=4, suppress_small=True
                ),
                "",
                "RECOVERED-PREVIEW COORDINATES:",
                self.coordinate_text(recovered_preview),
                "",
                "Recovery check: " + (
                    "PASS" if np.allclose(
                        recovered_preview, self.original_points
                    ) else "CHECK"
                )
            ])
        else:
            lines.extend([
                "INVERSE MATRIX:",
                "Not available: combined matrix is singular."
            ])

        self.details.configure(state="normal")
        self.details.delete("1.0", tk.END)
        self.details.insert("1.0", "\n".join(lines))
        self.details.configure(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = MatrixVisualizerApp(root)
    root.mainloop()
