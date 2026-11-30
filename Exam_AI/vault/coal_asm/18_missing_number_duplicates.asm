; KEYWORDS: missing number array duplicates remove unique sum formula 8086 assembly dosbox n-1 elements
; Program : an array of size N-1 holds values in 1..N with duplicates; one number is
;           missing. Remove duplicates, sum the unique values, subtract from
;           N*(N+1)/2 and print the missing number.
;           Example: {1,2,4,6,3,7,8}, N = 8 -> missing 5.
; Build   : nasm -f bin missing_number.asm -o missing.com
; Run     : DOSBox -> missing.com
; Expected output:
;   Unique values: 1 2 3 4 6 7 8
;   Missing number: 5

org 100h

section .data
source      db 1, 2, 4, 6, 3, 7, 8, 2, 4
sourceLen   dw 9
nValue      dw 8
uniquemsg   db "Unique values: $"
missmsg     db 13, 10, "Missing number: $"
newline     db 13, 10, "$"

section .text
start:
    ; ---- build the unique list -------------------------------------------
    mov cx, [sourceLen]
    mov si, 0
    mov di, 0               ; di = number of unique entries written
next_element:
    cmp cx, 0
    je unique_done
    mov al, [source + si]

    ; is AL already in unique[0..di-1] ?
    mov bx, 0
scan_unique:
    cmp bx, di
    jae add_unique
    cmp al, [unique + bx]
    je skip_element
    inc bx
    jmp scan_unique

add_unique:
    mov [unique + di], al
    inc di
skip_element:
    inc si
    dec cx
    jmp next_element

unique_done:
    mov [uniqueCount], di

    mov ah, 09h
    mov dx, uniquemsg
    int 21h
    mov cx, di
    mov si, 0
print_unique:
    mov al, [unique + si]
    xor ah, ah
    call print_number
    mov ah, 02h
    mov dl, ' '
    int 21h
    inc si
    loop print_unique

    ; ---- sum of unique values -------------------------------------------
    xor dx, dx              ; DX = sum of unique values
    mov cx, [uniqueCount]
    mov si, 0
sum_loop:
    cmp cx, 0
    je sum_done
    mov al, [unique + si]
    xor ah, ah
    add dx, ax
    inc si
    dec cx
    jmp sum_loop
sum_done:
    mov [uniqueSum], dx

    ; ---- expected total N*(N+1)/2 ---------------------------------------
    mov ax, [nValue]
    mov bx, ax
    inc bx
    mul bx                  ; DX:AX = N*(N+1)
    mov bx, 2
    div bx                  ; AX = expected total
    mov [expected], ax

    mov ax, [expected]
    sub ax, [uniqueSum]
    mov [missing], ax

    mov ah, 09h
    mov dx, missmsg
    int 21h
    mov ax, [missing]
    call print_number
    mov ah, 09h
    mov dx, newline
    int 21h

    mov ah, 08h
    int 21h
    mov ax, 4C00h
    int 21h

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
unique      resb 32
uniqueCount resw 1
uniqueSum   resw 1
expected    resw 1
missing     resw 1
