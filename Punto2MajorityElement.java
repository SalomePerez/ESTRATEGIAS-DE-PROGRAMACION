public class Punto2MajorityElement {

    public static int majorityElement(int[] arr) {
        if (arr == null || arr.length == 0) return -1;
        return majority(arr, 0, arr.length - 1);
    }

    // Divide el arreglo y obtiene candidatos de cada mitad.
    private static int majority(int[] arr, int left, int right) {
        if (left == right) return arr[left];

        int mid = left + (right - left) / 2;

        int leftCandidate = majority(arr, left, mid);
        int rightCandidate = majority(arr, mid + 1, right);

        if (leftCandidate == rightCandidate) return leftCandidate;

        int leftCount = countInRange(arr, leftCandidate, left, right);
        int rightCount = countInRange(arr, rightCandidate, left, right);

        int length = right - left + 1;

        if (leftCount > length / 2) return leftCandidate;
        if (rightCount > length / 2) return rightCandidate;

        return -1;
    }

    // Cuenta cuántas veces aparece el candidato en el rango actual.
    private static int countInRange(int[] arr, int candidate, int left, int right) {
        if (candidate == -1) return 0;

        int count = 0;

        for (int i = left; i <= right; i++) {
            if (arr[i] == candidate) {
                count++;
            }
        }

        return count;
    }

    public static void main(String[] args) {
        int[] arr = {2, 2, 1, 1, 1, 2, 2};
        int result = majorityElement(arr);

        System.out.println("Punto 2: Majority Element");
        System.out.println("Salida: " + result);
    }
}