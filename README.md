# Computer Architecture – Processor and Memory Design Projects

A collection of Computer Architecture assignments exploring processor architecture, instruction set design, assembly language programming, processor simulation, memory organization, and cache performance.

This repository contains three projects covering the Von Neumann IAS architecture, MIPS processor implementation, and set-associative cache simulation, implemented using Python, C++, and MIPS Assembly.

---

## Repository Overview

| Assignment | Project | Implementation |
|---|---|---|
| 01 | Von Neumann IAS Architecture Simulator | Python |
| 02 | MIPS Assembly and Processor Simulation | MIPS Assembly, Python, C++ |
| 03 | Set-Associative Cache Simulator | C++ |

---

## 1. Von Neumann IAS Architecture Simulator

<text>**Directory:** `Project_assignment_1_IAS/`</text>

A software implementation of the Von Neumann IAS computer architecture using Python.

### Project Overview

The project implements an IAS architecture simulator along with an assembler to convert assembly instructions into machine-level representations.

The simulator models the fundamental components and execution behavior of the IAS computer, providing an environment to execute programs using IAS-style instructions.

### Key Components

- **Assembler:** Converts assembly instructions into their corresponding machine representations.
- **Main Memory:** Stores instructions and data.
- **Instruction Execution:** Simulates instruction execution and updates architectural state.
- **Arithmetic Operations:** Supports arithmetic operations such as addition, subtraction, multiplication, and division.
- **Control Flow:** Implements jump and conditional jump operations.

### Additional Instructions

The implementation extends the basic IAS instruction set with additional instructions:

| Instruction | Function |
|---|---|
| `MAX M(X)` | Compares memory contents with the accumulator and retains the greater value. |
| `MIN M(X)` | Compares memory contents with the accumulator and retains the smaller value. |
| `LTHAN0 M(X)` | Checks whether the memory value is less than or equal to zero. |
| `EQ0 M(X)` | Checks whether the memory value is zero. |
| `MULT M(X)` | Multiplies the memory value with the accumulator. |
| `INPUT` | Accepts user input and updates the accumulator. |
| `STOP` | Terminates program execution. |

### Project Files

| File | Description |
|---|---|
| `assembler.py` | IAS assembler implementation. |
| `Von_Neumann IAS.py` | IAS architecture simulator. |
| `Assembly_Code.txt` | Assembly program input. |
| `Assembly_Code_new.txt` | Additional assembly code. |
| `Memory of the program.txt` | Program memory representation. |
| `Assignment_1_IAS_Report.pdf` | Project report. |
| `Computer Architecture Assignment 1_IAS.pdf` | Assignment specification. |

---

## 2. MIPS Assembly and Processor Simulation

**Directory:** `Project_assignment_2_MIPS/`

This assignment explores MIPS assembly programming, machine-code generation, and the implementation of a non-pipelined 32-bit MIPS processor using Python.

### Part A – MIPS Assembly Programming

Three computational problems are implemented using MIPS assembly:

1. **Fibonacci Sequence**
2. **HCF and LCM Calculation**
3. **Lattice Point Calculation**

The corresponding assembly programs are assembled into 32-bit MIPS machine instructions.

### Part B – Non-Pipelined MIPS Processor

A software model of a 32-bit non-pipelined MIPS processor is implemented in Python.

The processor follows the five-stage instruction execution model:

| Stage | Description |
|---|---|
| IF – Instruction Fetch | Fetches instructions from instruction memory. |
| ID – Instruction Decode | Decodes instructions and reads register operands. |
| EX – Execute | Performs arithmetic or logical operations. |
| MEM – Memory Access | Performs memory read/write operations. |
| WB – Write Back | Writes results back into the register file. |

### Processor Components

- 32-bit MIPS instruction representation.
- 32 general-purpose registers.
- Instruction memory.
- Byte-addressable data memory.
- Instruction fetch and decode.
- Arithmetic and logical operations.
- Memory access and register write-back.
- Program counter management.
- Support for R-type, I-type and J-type instructions.

### Implemented Programs

| Program | Description |
|---|---|
| Fibonacci | Computes the Fibonacci sequence. |
| HCF and LCM | Calculates the highest common factor and lowest common multiple of two integers. |
| Lattice Points | Calculates lattice points within a circle using an integer-based algorithm. |

### Project Files

| File / Directory | Description |
|---|---|
| `IMT2023566_Processor.py` | Main processor implementation. |
| `IMT2023566_Memory.py` | Memory implementation. |
| `instruction_memory.txt` | Instruction memory contents. |
| `assembly codes/` | MIPS assembly source files. |
| `Machine codes/` | Corresponding machine-code representations. |
| `Data memories/` | Data memory initialization files. |
| `programs/` | Original computational programs. |
| `MIPS_Instruction_Set.pdf` | MIPS instruction reference. |
| `Assignment_2_MIPS_Report.pdf` | Project report. |
| `Computer Architecture Assignment -2.pdf` | Assignment specification. |

---

## 3. Set-Associative Cache Simulator

**Directory:** `Project_assignment_3_Cache/`

A C++ implementation of a set-associative cache simulator to study cache behavior and memory performance using memory access traces.

### Project Overview

The simulator models a 32-bit address-based cache and evaluates its performance using five memory access traces:

- `gcc`
- `gzip`
- `mcf`
- `swim`
- `twolf`

The initial configuration uses:

| Parameter | Configuration |
|---|---|
| Cache Organization | 4-way Set Associative |
| Cache Size | 1024 KB |
| Block Size | 4 bytes |
| Address Width | 32 bits |
| Replacement Policy | LRU |

The simulator tracks cache hits and misses using tag matching and valid-bit information.

### Experimental Analysis

The assignment investigates the influence of three major cache design parameters.

**A. Effect of Cache Size**

Cache size is varied from 128 KB to 4096 KB while maintaining a fixed block size and associativity.

The miss rates of all five memory traces are measured and compared.

**B. Effect of Block Size**

Block size is varied from 1 byte to 128 bytes while keeping cache size fixed at 1024 KB and maintaining 4-way associativity.

The resulting miss rates are compared to understand the effect of spatial locality.

**C. Effect of Associativity**

Cache associativity is varied from 1-way to 64-way while keeping cache size fixed at 1024 KB and block size fixed at 4 bytes.

The hit rates are measured to investigate the impact of associativity on cache performance.

### Key Observations

- Different memory traces exhibit different cache miss characteristics.
- Increasing cache capacity does not necessarily produce identical improvements across all traces.
- Block size influences miss rates depending on the memory access pattern.
- Increasing associativity changes conflict-miss behavior.
- Cache performance depends on the interaction between workload characteristics and cache organization.

### Implementation Details

- Set-associative cache organization.
- Valid bits and tag matching.
- LRU-based replacement.
- Memory access trace processing.
- Hit and miss rate calculations.
- Graph generation using `matplotlib-cpp`.

### Project Files

| File | Description |
|---|---|
| `IMT2023065_IMT2023566_IMT2023602.cpp` | Main cache simulator implementation. |
| `Assignment_3_Cache_Report.pdf` | Assignment report. |
| `IMT2023065_IMT2023566_IMT2023602.pdf` | Detailed experimental report containing results and analysis. |

**Dependencies:** A C++ compiler, Python development headers, NumPy, Matplotlib, and the required `matplotlib-cpp` header. Memory trace files are external inputs and are not included in the uploaded project archive.

---

## Technologies and Concepts

| Category | Technologies / Concepts |
|---|---|
| Programming Languages | Python, C++, MIPS Assembly |
| Processor Architecture | Von Neumann IAS, MIPS |
| Instruction Set Architecture | IAS ISA, MIPS ISA |
| Processor Design | Five-Stage Non-Pipelined Processor |
| Memory Organization | Main Memory, Instruction Memory, Data Memory |
| Cache Architecture | Set-Associative Cache |
| Cache Replacement | Least Recently Used (LRU) |
| Performance Analysis | Cache Hit Rate, Cache Miss Rate |
| Visualization | Matplotlib, matplotlib-cpp |

---

## Repository Structure

```text
Computer-Architecture-Processor-Memory-Design-Projects/
│
├── Project_assignment_1_IAS/
│   ├── assembler.py
│   ├── Von_Neumann IAS.py
│   ├── Assembly_Code.txt
│   ├── Assembly_Code_new.txt
│   ├── Memory of the program.txt
│   ├── Assignment_1_IAS_Report.pdf
│   └── Computer Architecture Assignment 1_IAS.pdf
│
├── Project_assignment_2_MIPS/
│   ├── IMT2023566_Processor.py
│   ├── IMT2023566_Memory.py
│   ├── instruction_memory.txt
│   ├── assembly codes/
│   ├── Machine codes/
│   ├── Data memories/
│   ├── programs/
│   ├── Assignment_2_MIPS_Report.pdf
│   ├── Computer Architecture Assignment -2.pdf
│   └── MIPS_Instruction_Set.pdf
│
├── Project_assignment_3_Cache/
│   ├── IMT2023065_IMT2023566_IMT2023602.cpp
│   ├── Assignment_3_Cache_Report.pdf
│   └── IMT2023065_IMT2023566_IMT2023602.pdf
│
├── .gitignore
├── LICENSE
└── README.md
```

---

## License

This repository is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
