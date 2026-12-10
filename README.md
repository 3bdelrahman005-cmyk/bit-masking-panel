# bit-masking-panel


**Project:** Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler  
**Student Number:** 25360859427  
**Project Name:** Bit Maskeleme Paneli / Sanal Donanım Durum Paneli

## 1. Project Description

This project simulates an eight-component computer system using one 8-bit status register. Each bit represents one virtual hardware component:

| Bit | Component |
|---:|---|
| 0 | CPU |
| 1 | RAM |
| 2 | Disk |
| 3 | GPU |
| 4 | Network |
| 5 | Keyboard |
| 6 | Mouse |
| 7 | Display |

A bit value of `1` means that the component is ON. A bit value of `0` means that it is OFF.

## 2. ALU and Bitwise Operations

The ALU (Arithmetic Logic Unit) is the part of a processor that performs arithmetic and logical operations. This project demonstrates bitwise logic operations:

- **AND (`&`)**: used to check a selected bit and, together with NOT, to clear a bit.
- **OR (`|`)**: sets a selected bit to `1`.
- **XOR (`^`)**: toggles a selected bit.
- **NOT (`~`)**: inverts bits. The result is limited to 8 bits with `& 0xFF`.
- **Shift Left (`<<`)**: moves bits one position to the left.
- **Shift Right (`>>`)**: moves bits one position to the right.

## 3. How to Run

1. Install Python 3.
2. Open a terminal in this project folder.
3. Run:

```bash
python bit_masking_panel.py
```

On some systems, use `python3` instead of `python`.

## 4. Menu

| Option | Operation | Purpose |
|---:|---|---|
| 1 | Enable (OR) | Turn one component ON |
| 2 | Disable (AND + NOT) | Turn one component OFF |
| 3 | Toggle (XOR) | Change ON to OFF or OFF to ON |
| 4 | Check (AND) | Read the selected component state |
| 5 | Invert (NOT) | Invert all eight bits |
| 6 | Shift Left | Shift register left by one bit |
| 7 | Shift Right | Shift register right by one bit |
| 8 | Reset | Set all bits to zero |
| 0 | Exit | Close the program |

After every successful operation, the program displays the binary, hexadecimal, and decimal register values and the ON/OFF state of all eight components.

## 5. Example

If CPU (bit 0) and GPU (bit 3) are enabled, the register becomes:

- Binary: `00001001`
- Hexadecimal: `0x09`
- Decimal: `9`

## 6. Files

- `bit_masking_panel.py` — Python source code.
- `Project_Report.pdf` — Turkish project report.

## 7. Scope

This is a software simulation. It does not switch real computer hardware on or off. The eight names represent virtual components whose states are stored in an 8-bit integer.

