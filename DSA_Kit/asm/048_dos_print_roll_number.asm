; KEYWORDS: roll number print dos interrupt 21h string name
; Task   : Roll number printed with DOS services
; Build  : nasm -f bin 048_dos_print_roll_number.asm -o 048_dos_print_roll_number.com
; Run    : 048_dos_print_roll_number.com
[org 0x100]
jmp start

line1: db 'Roll No: 25F0537', 13, 10, '$'
line2: db 'Name   : Asmad Nadeem', 13, 10, '$'
line3: db 'Course : COAL', 13, 10, '$'

start:
    mov ah, 0x09
    mov dx, line1
    int 0x21
    mov ah, 0x09
    mov dx, line2
    int 0x21
    mov ah, 0x09
    mov dx, line3
    int 0x21
    mov ax, 0x4C00
    int 0x21
