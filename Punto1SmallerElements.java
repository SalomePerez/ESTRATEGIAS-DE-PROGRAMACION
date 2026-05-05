import java.util.Arrays;

public class Punto1SmallerElements {

    // Guarda el valor y su posición original.
    static class Item {
        int value;
        int index;

        Item(int value, int index) {
            this.value = value;
            this.index = index;
        }
    }

    public static int[] countSmallerRight(int[] arr) {
        int n = arr.length;
        int[] answer = new int[n];
        Item[] items = new Item[n];

        // Se guarda cada valor con su índice original.
        for (int i = 0; i < n; i++) {
            items[i] = new Item(arr[i], i);
        }

        mergeSort(items, 0, n - 1, answer);
        return answer;
    }

    // Divide el arreglo en mitades.
    private static void mergeSort(Item[] items, int left, int right, int[] answer) {
        if (left >= right) return;

        int mid = left + (right - left) / 2;

        mergeSort(items, left, mid, answer);
        mergeSort(items, mid + 1, right, answer);

        merge(items, left, mid, right, answer);
    }

    // Combina las mitades y cuenta menores provenientes de la derecha.
    private static void merge(Item[] items, int left, int mid, int right, int[] answer) {
        Item[] temp = new Item[right - left + 1];

        int i = left;
        int j = mid + 1;
        int k = 0;
        int smallerFromRight = 0;

        while (i <= mid && j <= right) {
            if (items[j].value < items[i].value) {
                smallerFromRight++;
                temp[k++] = items[j++];
            } else {
                answer[items[i].index] += smallerFromRight;
                temp[k++] = items[i++];
            }
        }

        while (i <= mid) {
            answer[items[i].index] += smallerFromRight;
            temp[k++] = items[i++];
        }

        while (j <= right) {
            temp[k++] = items[j++];
        }

        for (int p = 0; p < temp.length; p++) {
            items[left + p] = temp[p];
        }
    }

    public static void main(String[] args) {
        int[] arr = {5, 2, 6, 1, 3};
        int[] result = countSmallerRight(arr);

        System.out.println("Punto 1: Smaller Elements Count");
        System.out.println("Entrada: " + Arrays.toString(arr));
        System.out.println("Salida:  " + Arrays.toString(result));
    }
}