using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace semana_7
{
    internal class Program
    {
        static void Main(string[] args)
        {
            Random rnd = new Random();
            int secreto = rnd.Next(1, 21);
            int intentos = 3;

            Console.WriteLine("***************************************************");
            Console.WriteLine("*         Bienvenidos al juego adivinador         *");
            Console.WriteLine("*                                                 *");
            Console.WriteLine("*  1.Ud debe de adivinar un número entre 1 y 20   *");
            Console.WriteLine("*  2. Ud. tiene 3 intentos                       *");
            Console.WriteLine("*  3. Por cada falla se le otorga una pista      *");
            Console.WriteLine("***************************************************");

            do 
            {
                Console.Write("\nIngrese número");
                int numero = int.Parse(Console.ReadLine());

                if (numero == secreto)
                {
                    Console.WriteLine("\nAdivinaste!");
                    return;
                }
                else
                {
                    intentos--;
                    if (numero < secreto)
                        Console.WriteLine($"Pista: El número es mayor. Le quedan {intentos}");
                    else
                        Console.WriteLine($"Pistal: El número es menos. Le quedan {intentos}");
                }
            } while (intentos > 0);
            Console.WriteLine("\nNo lograste adivinar el número: ", secreto);
        }
    }
}
