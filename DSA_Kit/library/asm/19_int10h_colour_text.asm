; KEYWORDS: int 10h service 13h bios video write string attribute colour text mode 8086 assembly dosbox
; Program : clear the screen with BIOS video services and print text through
;           INT 10h service 13h (write string) with different attributes.
;           This is the pattern COAL Assignment 3 Part A asks for.
; Build   : nasm -f bin int10h_text.asm -o vidtext.com
; Run     : DOSBox -> vidtext.com
; Expected output:
;   line 1 in white:    DSA_KIT VIDEO TEST
;   line 3 in green:    BIOS INT 10h SERVICE 13h
;   line 5 in cyan:     ATTRIBUTE 0x0B
;   line 7 in red:      PRESS ANY KEY

org 100h

section .data
line1       db "DSA_KIT VIDEO TEST"
line1Len    equ $ - line1
line2       db "BIOS INT 10h SERVICE 13h"
line2Len    equ $ - line2
line3       db "ATTRIBUTE 0x0B"
line3Len    equ $ - line3
line4       db "PRESS ANY KEY"
line4Len    equ $ - line4

section .text
start:
    ; text mode 3, 80x25
    mov ah, 00h
    mov al, 03h
    int 10h

    ; hide the cursor
    mov ah, 01h
    mov cx, 2000h
    int 10h

    ; row 1, column 20, white on black (0x07)
    mov ah, 13h
    mov al, 01h             ; AL=1 : string, cursor moves
    mov bh, 00h             ; page 0
    mov bl, 07h             ; attribute
    mov cx, line1Len
    mov dh, 1
    mov dl, 20
    push cs
    pop es
    mov bp, line1
    int 10h

    ; row 3, column 16, green (0x0A)
    mov ah, 13h
    mov al, 01h
    mov bh, 00h
    mov bl, 0Ah
    mov cx, line2Len
    mov dh, 3
    mov dl, 16
    push cs
    pop es
    mov bp, line2
    int 10h

    ; row 5, column 20, cyan (0x0B)
    mov ah, 13h
    mov al, 01h
    mov bh, 00h
    mov bl, 0Bh
    mov cx, line3Len
    mov dh, 5
    mov dl, 20
    push cs
    pop es
    mov bp, line3
    int 10h

    ; row 7, column 22, red (0x0C)
    mov ah, 13h
    mov al, 01h
    mov bh, 00h
    mov bl, 0Ch
    mov cx, line4Len
    mov dh, 7
    mov dl, 22
    push cs
    pop es
    mov bp, line4
    int 10h

    ; wait for a key with BIOS keyboard service INT 16h
    mov ah, 00h
    int 16h

    ; back to text mode and exit
    mov ah, 00h
    mov al, 03h
    int 10h

    mov ax, 4C00h
    int 21h
