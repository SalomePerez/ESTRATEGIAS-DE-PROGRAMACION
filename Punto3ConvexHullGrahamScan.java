import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Punto3ConvexHullGrahamScan {

    static class Point {
        long x;
        long y;

        Point(long x, long y) {
            this.x = x;
            this.y = y;
        }

        @Override
        public String toString() {
            return "(" + x + ", " + y + ")";
        }
    }

    // Producto cruzado para saber el tipo de giro.
    private static long cross(Point a, Point b, Point c) {
        return (b.x - a.x) * (c.y - a.y)
             - (b.y - a.y) * (c.x - a.x);
    }

    private static long distanceSquared(Point a, Point b) {
        long dx = a.x - b.x;
        long dy = a.y - b.y;
        return dx * dx + dy * dy;
    }

    public static List<Point> convexHull(Point[] points) {
        int n = points.length;

        if (n < 3) return Arrays.asList(points);

        // Se busca el punto pivote: menor Y, y si empata, menor X.
        int pivotIndex = 0;

        for (int i = 1; i < n; i++) {
            if (points[i].y < points[pivotIndex].y ||
               (points[i].y == points[pivotIndex].y && points[i].x < points[pivotIndex].x)) {
                pivotIndex = i;
            }
        }

        Point aux = points[0];
        points[0] = points[pivotIndex];
        points[pivotIndex] = aux;

        Point pivot = points[0];

        // Se ordenan los puntos por ángulo polar respecto al pivote.
        Arrays.sort(points, 1, n, (p1, p2) -> {
            long orientation = cross(pivot, p1, p2);

            if (orientation == 0) {
                return Long.compare(distanceSquared(pivot, p1), distanceSquared(pivot, p2));
            }

            return orientation > 0 ? -1 : 1;
        });

        List<Point> hull = new ArrayList<>();

        // Se eliminan los puntos que generan un giro no válido.
        for (Point point : points) {
            while (hull.size() >= 2 &&
                    cross(hull.get(hull.size() - 2), hull.get(hull.size() - 1), point) <= 0) {
                hull.remove(hull.size() - 1);
            }

            hull.add(point);
        }

        return hull;
    }

    public static void main(String[] args) {
        Point[] points = {
                new Point(0, 3),
                new Point(1, 1),
                new Point(2, 2),
                new Point(4, 4),
                new Point(0, 0),
                new Point(1, 2),
                new Point(3, 1),
                new Point(3, 3)
        };

        List<Point> result = convexHull(points);

        System.out.println("Punto 3: Convex Hull con Graham Scan");
        System.out.println("Puntos de la envolvente convexa:");

        for (Point point : result) {
            System.out.println(point);
        }
    }
}