; KEYWORDS: display memory hello world video memory direct b800 string write
; Task   : Hello World written straight into video memory
; Build  : nasm -f bin 001_video_hello_world.asm -o 001_video_hello_world.com
; Run    : 001_video_hello_world.com
[org 0x100]
jmp start

msg:  db 'Hello World', 0        ; the text, 0 marks the end
attr: db 0x07                    ; white on black

start:
    mov ax, 0xB800               ; colour text video memory
    mov es, ax                   ; ES points at it
    mov si, msg                  ; SI walks the string
    xor di, di                   ; DI walks the screen (top left)
next_char:
    lodsb                        ; AL = [DS:SI], SI = SI + 1
    cmp al, 0                    ; end of string?
    je done
    mov ah, [attr]               ; AH = colour byte
    stosw                        ; [ES:DI] = AX, DI = DI + 2
    jmp next_char
done:
    mov ax, 0x4C00               ; DOS: terminate program
    int 0x21
