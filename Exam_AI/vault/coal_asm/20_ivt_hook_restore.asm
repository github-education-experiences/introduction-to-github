; KEYWORDS: interrupt vector table ivt hook restore int 1ch timer tick int 21h 35h 25h 8086 assembly dosbox
; Program : save the old INT 1Ch (timer tick) vector, point it at our own handler,
;           call it five times, then restore the old vector before exiting.
;           This is the hook / call / unhook pattern of COAL Assignment 3 Part C.
; Build   : nasm -f bin ivt_hook.asm -o ivt.com
; Run     : DOSBox -> ivt.com
; Expected output:
;   old INT 1Ch vector saved
;   handler installed
;   tick 1
;   tick 2
;   tick 3
;   tick 4
;   tick 5
;   old vector restored

org 100h

section .data
msgSaved    db "old INT 1Ch vector saved", 13, 10, "$"
msgHook     db "handler installed", 13, 10, "$"
msgTick     db "tick $"
msgRestore  db 13, 10, "old vector restored", 13, 10, "$"
newline     db 13, 10, "$"

section .text
start:
    ; ---- read the current INT 1Ch vector: AH=35h, AL=1Ch -> ES:BX ---------
    mov ax, 351Ch
    int 21h
    mov [oldOffset], bx
    mov [oldSegment], es

    mov ah, 09h
    mov dx, msgSaved
    int 21h

    ; ---- install our handler: AH=25h, AL=1Ch, DS:DX = handler -------------
    mov ax, 251Ch
    mov dx, tickHandler
    int 21h

    mov ah, 09h
    mov dx, msgHook
    int 21h

    ; ---- call the new handler five times --------------------------------
    mov cx, 5
    mov [tickCount], cx
call_loop:
    cmp cx, 0
    je calls_done
    push cx
    int 1Ch                 ; runs our handler, which prints the tick number
    pop cx
    dec cx
    jmp call_loop
calls_done:

    ; ---- restore the old vector ----------------------------------------
    mov ax, 251Ch
    mov dx, [oldOffset]
    mov ds, [oldSegment]
    int 21h

    push cs
    pop ds                  ; get our data segment back for the message

    mov ah, 09h
    mov dx, msgRestore
    int 21h

    mov ah, 08h
    int 21h
    mov ax, 4C00h
    int 21h

; tickHandler : prints "tick n" and returns with IRET (interrupts must return
; through IRET, not RET, because the CPU pushed flags, CS and IP).
tickHandler:
    push ax
    push bx
    push cx
    push dx
    push ds

    push cs
    pop ds

    mov ah, 09h
    mov dx, msgTick
    int 21h

    mov ax, [tickNumber]
    inc ax
    mov [tickNumber], ax

    push ax
    mov ah, 0
    call print_number
    pop ax

    mov ah, 09h
    mov dx, newline
    int 21h

    pop ds
    pop dx
    pop cx
    pop bx
    pop ax
    iret

print_number:
    push ax
    push bx
    push cx
    push dx
    mov cx, 0
    mov bx, 10
.divide:
    xor dx, dx
    div bx
    push dx
    inc cx
    test ax, ax
    jnz .divide
.print:
    pop dx
    add dl, '0'
    mov ah, 02h
    int 21h
    loop .print
    pop dx
    pop cx
    pop bx
    pop ax
    ret

section .bss
oldOffset   resw 1
oldSegment  resw 1
tickNumber  resw 1
tickCount   resw 1
