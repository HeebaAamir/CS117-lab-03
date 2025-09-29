#CS117-LAB-03
1. Assembly Reflections
○ What did you notice about registers and instructions?
A: Registers are small  temporary storage in CPU. Instructions are human readable commands that tell CPU what to do with data. Instructions operate on these registers for data manipulation.
○ How is coding in Assembly different from Python?
A: Python is easier and faster for building projects compared to Assembly because Python has simpler syntax, built-in data types, and libraries that handle complex operations. It abstracts away low level details like memory management, letting user focus on logic.
3. Python Reflections
○ Why is Python easier/faster for building the same project?
A: Python is easier and faster because it has simpler syntax, built-in data types and libraries. It abstracts away low level details like memory management allowing user to focus on logic and have a swift experience.
○ Which features of Python help abstraction (variables, functions, loops)?
A: Python's variables handle data types dynamically, functions encapsulate logic and loops simplify iteration. These features help abstraction by reducing complexity and focusing on logic.
 Comparison Table - Assembly vs Python

| Feature          | Assembly Example | Python Example | Notes                                                                 |
|------------------|------------------|----------------|-----------------------------------------------------------------------|
| Variable storage | Register (EAX)   | `x = 5`        | Assembly uses CPU registers for storage, while Python uses variables in memory. |
| Printing output  | `INT 21h`        | `print()`      | Assembly uses system interrupts for I/O, Python uses built-in functions. |
| Arithmetic       | `ADD AX, BX`     | `x + y`        | Both perform arithmetic operations, but Python is higher-level and abstracts hardware details. |

