import Bloco_1
import Bloco_2
import Bloco_3
import Bloco_4
import Bloco_5
import Bloco_6
import Bloco_7
import Bloco_8
import Bloco_9
import Bloco_10
import Bloco_11
import Bloco_12

Blocks = (
    (Bloco_1, range(1, 11)),
    (Bloco_2, range(11, 21)),
    (Bloco_3, range(21, 31)),
    (Bloco_4, range(31, 41)),
    (Bloco_5, range(41, 51)),
    (Bloco_6, range(51, 61)),
    (Bloco_7, range(61, 71)),
    (Bloco_8, range(71, 79)),
    (Bloco_9, range(79, 87)),
    (Bloco_10, range(87, 95)),
    (Bloco_11, range(95, 98)),
    (Bloco_12, range(98, 101)),
)


Exercises = {
    str(number): getattr(block, f"exercicio_{number}")

    for block, numbers in Blocks
    for number in numbers
}


def run_all_exercises():
    for number in range(1, 101):
        Exercises[str(number)]()

def run_specific():
    Exercise = input("Type a number of a specific Exercice")

Exercises["0"] = run_all_exercises

def main():
    Selected = input("\n[ 0 ] -  Run all exercises in order!\n[ 1 >> 100 ] - Specific exercise!\n")
    Str_Selected = f"{Selected}"
    Exercises[Str_Selected]()

if __name__ == "__main__":
    main()
