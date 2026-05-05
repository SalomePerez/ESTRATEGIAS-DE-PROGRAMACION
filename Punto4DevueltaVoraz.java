import java.util.Arrays;

public class Punto4DevueltaVoraz {

    public static int[] devueltaVoraz(int monto, int[] denominaciones, int[] disponibilidad) {
        if (monto % 10000 != 0) {
            throw new IllegalArgumentException("El monto debe ser múltiplo de 10.000");
        }

        if (denominaciones.length != disponibilidad.length) {
            throw new IllegalArgumentException("Los arreglos deben tener el mismo tamaño");
        }

        int n = denominaciones.length;
        int[] usados = new int[n];
        Integer[] indices = new Integer[n];

        for (int i = 0; i < n; i++) {
            indices[i] = i;
        }

        // Se ordenan las denominaciones de mayor a menor usando sus índices.
        Arrays.sort(indices, (a, b) -> Integer.compare(denominaciones[b], denominaciones[a]));

        int restante = monto;

        // Enfoque voraz: tomar primero la mayor denominación posible.
        for (int idx : indices) {
            int necesarios = restante / denominaciones[idx];
            int aUsar = Math.min(necesarios, disponibilidad[idx]);

            usados[idx] = aUsar;
            restante -= aUsar * denominaciones[idx];
        }

        if (restante != 0) return null;

        return usados;
    }

    private static void imprimirResultado(int monto, int[] denominaciones, int[] resultado) {
        System.out.println("Monto solicitado: " + monto);

        if (resultado == null) {
            System.out.println("No es posible entregar el monto con el enfoque voraz.");
            return;
        }

        int totalBilletes = 0;
        int totalEntregado = 0;

        for (int i = 0; i < denominaciones.length; i++) {
            System.out.println("Billetes de " + denominaciones[i] + ": " + resultado[i]);
            totalBilletes += resultado[i];
            totalEntregado += denominaciones[i] * resultado[i];
        }

        System.out.println("Total entregado: " + totalEntregado);
        System.out.println("Total de billetes usados: " + totalBilletes);
    }

    public static void main(String[] args) {
        int[] denominaciones = {10000, 20000, 50000, 100000};
        int[] disponibilidad = {3, 2, 1, 5};
        int monto = 280000;

        int[] resultado = devueltaVoraz(monto, denominaciones, disponibilidad);

        System.out.println("Punto 4: Devuelta con billetes limitados");
        imprimirResultado(monto, denominaciones, resultado);
    }
}