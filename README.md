# Python Mathematical Toolkit: 2D Coordinate Geometry Data Type

A custom Python implementation of **2D Coordinate Geometry** data types designed to handle algebraic and geometric operations effortlessly. This project utilizes Object-Oriented Programming (OOP) principles to represent and manipulate points and lines as native geometric objects in a 2D plane.

## 🚀 Key Features

* **Point Computations:** Built-in methods for calculating Euclidean distance, distance from the origin $(0,0)$, and finding the mid-point between coordinates.
* **Line Relationships:** Includes logic to determine the relationship between two lines (Parallel, Perpendicular, or Intersecting) and calculates the exact angle between them.
* **Point-Line Interactivity:** Easily verify if a point lies on a specific line equation and calculate the shortest perpendicular distance from any point to a line.
* **Line Characteristics:** Instantly extract crucial properties of a line such as its Slope (Gradient), X-intercept, and Y-intercept.
* **Interactive CLI:** A user-friendly command-line menu interface that allows users to seamlessly execute complex coordinate geometry computations step-by-step.

## 📐 Mathematical Logic

The toolkit implements 2D coordinate geometry math using the `Point` and `Line` classes with the following formulas and logic:

| Operation | Python Method / Logic | Formula / Logic Used |
| :--- | :--- | :--- |
| **Distance b/w 2 Points** | `p1.distance(p2)` | $d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$ |
| **Distance From Origin** | `p1.distance_from_origin()` | $d = \sqrt{x^2 + y^2}$ |
| **Mid Point** | `p1.midpoint(p2)` | $M = \left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}\right)$ |
| **Point Lies on Line** | `l.line_lie(p1)` | Checks if $Ax_1 + By_1 + C = 0$ |
| **Distance: Point to Line**| `l.distance_point_line(p1)` | $d = \frac{\|Ax_1 + By_1 + C\|}{\sqrt{A^2 + B^2}}$ |
| **Line Intersection Check**| `l1.lines_intersect(l2)` | Intersection if $A_1B_2 \neq A_2B_1$ |
| **Slope of a Line** | `l1.slope()` | $m = -\frac{A}{B}$ *(where $B \neq 0$)* |
| **X & Y Intercepts** | `l1.x_y_intercept()` | $x\text{-int} = -\frac{C}{A}$, $y\text{-int} = -\frac{C}{B}$ |
| **Angle Between Lines** | `l1.angle_bw_lines(l2)` | $\theta = \arccos\left(\frac{\|A_1A_2 + B_1B_2|}{\sqrt{A_1^2+B_1^2} \cdot \sqrt{A_2^2+B_2^2}}\right)$ |
| **Parallel / Perpendicular**| `l1.parallel_perpendicular(l2)`| Parallel if $A_1B_2 = A_2B_1$<br>Perpendicular if $A_1A_2 + B_1B_2 = 0$ |

## 💻 How to Use

1. **Clone the Repository:**
    ```bash
   git clone [https://github.com/moizcoder01/Python-Mathematical-Toolkit-2D-Geometry.git](https://github.com/moizcoder01/Python-Mathematical-Toolkit-2D-Geometry.git)
    ```
2. **Run the Script:**
    ```bash
    python "DataType creation 4.py"
    ```
3. **Follow the Prompts:**
    * Select an operation from the menu (1-11).
    * Enter coordinates in $x, y$ format when prompted.
    * View the calculated result.
