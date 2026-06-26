import math
class Point:
    def __init__(self, x, y):
        self.x_cod = x
        self.y_cod = y
    
    def __str__(self):
        return '({},{})'.format(self.x_cod, self.y_cod)
    
    #for distance d=√((x2 – x1)² + (y2 – y1)²)
    def distance(self, another):
        d = ((self.x_cod - another.x_cod)**2 + (self.y_cod - another.y_cod)**2)**0.5
        return d
    
    #for distance from origin d=√((x2 – x1)² + (y2 – y1)²) where (0,0) so d=√((x)² + (y)²)
    def distance_from_origin(self):
        d = (self.x_cod**2 + self.y_cod**2)**0.5
        return d
    
    #for mid point: mid_x = (x1 + x2)/2, mid_y = (y1 + y2)/2
    def midpoint(self, another):
        mid_x = (self.x_cod + another.x_cod) / 2
        mid_y = (self.y_cod + another.y_cod) / 2
        return mid_x, mid_y
    
class Line:
    def __init__(self, A, B, C=0):
        self.A = A
        self.B = B
        self.C = C
    
    def __str__(self):
        return '{}x + {}y + {} = 0'.format(self.A, self.B, self.C)
    
#for lying on line => when points(1,2) put on the line eq 2x+3y+4 = 0,
#these (1,2) put in place of x and y and if 0=0 then the eq. satisfied.    
    def line_lie(line, point):
        if line.A*point.x_cod + line.B*point.y_cod + line.C == 0:
            return "It lies on the line"
        else:
            return "It does not lie on the line"

#distance bw point and a line => d = |Ax1 + By1 + C|]/ √(A2 + B2)
    def distance_point_line(line, point):
        d = abs(line.A*point.x_cod + line.B*point.y_cod + line.C) / (line.A**2 + line.B**2)**0.5
        return d
    
#lines intersect or not => slope1 not equal to slope 2,
#Cross-multiplication: A1*B2 != A2*B1
    def lines_intersect(line1, line2):
        if line1.A * line2.B != line2.A * line1.B:
            return "Lines intersects"
        else: 
            return "Lines do not intersects"

#for slope = -A/B (B zero nahi hona chahiye) 
    def slope(self):
        if self.B == 0:
            return "ERROR: Denominator cannot be zero!"
        else:
            return -(self.A / self.B)
        
#for x_intercept = -C/A, y_intercept = -C/B
    def x_y_intercept(self):
        x = -(self.C / self.A) if self.A != 0 else "Undefined (Horizontal)"
        y = -(self.C / self.B) if self.B != 0 else "Undefined (Vertical)"
        return x,y
    
#for angle b/w two lines theta = acos(|A1A2 + B1B2| / (sqrt(A1^2+B1^2) * sqrt(A2^2+B2^2)))
    def angle_bw_lines(self, another):
        num = abs(self.A*another.A + self.B*another.B)
        den = (math.sqrt((self.A**2) + (self.B**2)) * math.sqrt((another.A**2) + (another.B**2)))
        cos = num / den
        angle = math.acos(cos)
        return math.degrees(angle)

#for Parallel: A1*B2 == A2*B1, Perpendicular: A1*A2 + B1*B2 == 0
    def parallel_perpendicular(self, another):
        if self.A * another.B == another.A * self.B:
            return "Lines are Parallel."
        elif self.A * another.A + self.B * another.B == 0:
            return "Lines are Perpendicular."
        else:
            return "Neither Parallel Nor Perpendicular."
                       
while True:
    print("=============CHOOSE OPERATION===============")
    user_input = input("""
Enter 1 for Distance Between Two Points.
Enter 2 for Distance From Origin.
Enter 3 for Mid Point.                       
Enter 4 for Checking Line Lie On The Point.
Enter 5 for Distance Between Point And a Line.
Enter 6 for Checking The Lines Intersects Or Not.
Enter 7 for Slope of a Line.
Enter 8 for X & Y Intercepts.
Enter 9 for Angle Between Two Lines.
Enter 10 for Checking a Line is Parallel/Perpendicular.
Enter 11 to Exit.        
Select: """)
    try:

        if user_input == '1':
            x1 = int(input("Enter x1: "))
            y1 = int(input("Enter y1: "))
            p1 = Point(x1, y1)

            x2 = int(input("Enter x2: "))
            y2 = int(input("Enter y2: "))
            p2 = Point(x2, y2)
            print("==========DISTANCE===========")
            print(f"Distance between {p1} and {p2} is: {p1.distance(p2):.2f}")

        elif user_input == '2':
            x1 = int(input("Enter x1: "))
            y1 = int(input("Enter y1: "))
            p1 = Point(x1, y1)

            print("==========DISTANCE FROM ORIGIN===========")
            print(f"Distance of {p1} from (0,0) is: {p1.distance_from_origin():.2f}")

        elif user_input == '3':
            x1 = int(input("Enter x1: "))
            y1 = int(input("Enter y1: "))
            p1 = Point(x1, y1)

            x2 = int(input("Enter x2: "))
            y2 = int(input("Enter y2: "))
            p2 = Point(x2, y2)
            print("==========MID-POINT===========")
            print(f"Distance between {p1} and {p2} is: {p1.midpoint(p2)}")

        elif user_input == '4':
            print("For Line: ")
            a = int(input("Enter A: "))
            b = int(input("Enter B: "))
            c = int(input("Enter C: "))
            l = Line(a,b,c)
            print("For Point")
            x1 = int(input("Enter x1: "))
            y1 = int(input("Enter y1: "))
            p1 = Point(x1, y1)

            print("==========LINE LIE===========")
            print(f"For Point {p1} and Line {l}, we can say that:\n{l.line_lie(p1)}")

        elif user_input == '5':
            print("For Line: ")
            a = int(input("Enter A: "))
            b = int(input("Enter B: "))
            c = int(input("Enter C: "))
            l = Line(a,b,c)
            print("For Point")
            x1 = int(input("Enter x1: "))
            y1 = int(input("Enter y1: "))
            p1 = Point(x1, y1)

            print("==========DISTANCE B/W POINT & LINE===========")
            print(f"Distance b/w {p1} and {l} is: {l.distance_point_line(p1):.2f}")
        
        elif user_input == '6':
            print("For Line 1: ")
            a = int(input("Enter A: "))
            b = int(input("Enter B: "))
            c = int(input("Enter C: "))
            l1 = Line(a,b,c)
            print("For Line 2: ")
            a = int(input("Enter A: "))
            b = int(input("Enter B: "))
            c = int(input("Enter C: "))
            l2 = Line(a,b,c)

            print("==========LINES INTERSECTION===========")
            print(f"For a line {l1} and line {l2}, we can say that:\n{l1.lines_intersect(l2)}")
        
        elif user_input == '7':
            print("For Line: ")
            a = int(input("Enter A: "))
            b = int(input("Enter B: "))
            c = int(input("Enter C: "))
            l1 = Line(a,b,c)
            print("==========SLOPE OF A LINE===========")
            print(f"Slope of {l1} is: {l1.slope():.2f}")
        
        elif user_input == '8':
            print("For Line: ")
            a = int(input("Enter A: "))
            b = int(input("Enter B: "))
            c = int(input("Enter C: "))
            l1 = Line(a,b,c)
            print("==========X - Y INTERCEPTS===========")
            print(f"X-Y Intercepts of {l1} is: {l1.x_y_intercept()}")

        elif user_input == '9':
            print("For Line 1 when C is zero: ")
            a = int(input("Enter A: "))
            b = int(input("Enter B: "))
            l1 = Line(a,b)
            print("For Line 2 when C is zero: ")
            a = int(input("Enter A: "))
            b = int(input("Enter B: "))
            l2 = Line(a,b)
            print("==========ANGLE BETWEEN TWO LINES===========")
            print(f"Angle Between {l1} and {l2} is: {l1.angle_bw_lines(l2):.2f} deg")
        
        elif user_input == '10':
            print("For Line 1: ")
            a = int(input("Enter A: "))
            b = int(input("Enter B: "))
            c = int(input("Enter C: "))
            l1 = Line(a,b,c)
            print("For Line 2: ")
            a = int(input("Enter A: "))
            b = int(input("Enter B: "))
            c = int(input("Enter C: "))
            l2 = Line(a,b,c)
            print("==========PARALLEL OR PERPENDICULAR===========")
            print(f"For a line {l1} and line {l2}, we can say that\n{l1.parallel_perpendicular(l2)}")

        elif user_input == '11':
            print("Exiting....Done")
            break

        else:
            print("ERROR! Invalid Input")

    except(ValueError, IndexError):
        print("ERROR: Pls enter a valid input! (integers)")