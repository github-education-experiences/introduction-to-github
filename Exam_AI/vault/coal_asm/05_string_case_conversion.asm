; KEYWORDS: 8086 assembly coal dosbox string case conversion upper lower to upper to lower ascii 0ah characters
; Program : read a string and print it in UPPER case and in lower case.
; Build   : masm/tasm -> case.asm, link16 case.obj
; Run     : DOSBox -> case.exe
; Expected output:
;   Enter a string: Hello World
;   In UPPER case : HELLO WORLD
;   In lower case : hello world
;   Press any key to exit...
.model small
.stack 100h

.data
    enterprompt db 0dh, 0ah, 'Enter a string: $'
    upperprompt db 0dh, 0ah, 'In UPPER case : $'
    lowerprompt db 0dh, 0ah, 'In lower case : $'
    endmsg      db 0dh, 0ah, 'Press any key to exit...$'
    buffer      db 60, 0, 60 dup('$')

.code
main proc
    mov ax, @data
    mov ds, ax

    mov dx, offset enterprompt
    mov ah, 09h
    int 21h

    mov dx, offset buffer
    mov ah, 0ah
    int 21h

    mov dx, offset upperprompt
    mov ah, 09h
    int 21h
    call print_upper

    mov dx, offset lowerprompt
    mov ah, 09h
    int 21h
    call print_lower

    mov dx, offset endmsg
    mov ah, 09h
    int 21h
    mov ah, 01h
    int 21h

    mov ax, 4c00h
    int 21h
main endp

print_upper proc
    mov si, offset buffer
    add si, 2
    mov cl, [buffer+1]
    xor ch, ch
    cmp cx, 0
    je upper_done
upper_loop:
    mov dl, [si]
    cmp dl, 'a'
    jb upper_print
    cmp dl, 'z'
    ja upper_print
    sub dl, 20h
upper_print:
    mov ah, 02h
    int 21h
    inc si
    loop upper_loop
upper_done:
    ret
print_upper endp

print_lower proc
    mov si, offset buffer
    add si, 2
    mov cl, [buffer+1]
    xor ch, ch
    cmp cx, 0
    je lower_done
lower_loop:
    mov dl, [si]
    cmp dl, 'A'
    jb lower_print
    cmp dl, 'Z'
    ja lower_print
    add dl, 20h
lower_print:
    mov ah, 02h
    int 21h
    inc si
    loop lower_loop
lower_done:
    ret
print_lower endp

end main
